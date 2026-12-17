import unittest
from unittest.mock import patch

from aiogram.types import InlineKeyboardButton

from keyboards.formatting import UnicodeBoldInlineKeyboardMarkup, unicode_bold
from keyboards.menu import (
    admin_panel_keyboard,
    admin_plan_list_keyboard,
    plans_list_keyboard,
    stars_admin_plan_list_keyboard,
)


class PlanSelectionKeyboardTests(unittest.TestCase):
    def test_unicode_bold_preserves_unsupported_characters_and_is_idempotent(self):
        self.assertEqual(unicode_bold("Seee Myyy Bi00"), "𝗦𝗲𝗲𝗲 𝗠𝘆𝘆𝘆 𝗕𝗶𝟬𝟬")
        self.assertEqual(unicode_bold("Pay ₹99! 😀"), "𝗣𝗮𝘆 ₹𝟵𝟵! 😀")
        self.assertEqual(unicode_bold("𝗣𝗮𝘆"), "𝗣𝗮𝘆")

    def test_markup_formats_labels_without_changing_actions_or_layout(self):
        keyboard = UnicodeBoldInlineKeyboardMarkup(inline_keyboard=[
            [
                InlineKeyboardButton(text="FamApp ₹99 🟢", callback_data="payment_method:2:famapp"),
                InlineKeyboardButton(text="Support", url="https://example.com"),
            ],
        ])

        self.assertEqual(len(keyboard.inline_keyboard), 1)
        self.assertEqual(len(keyboard.inline_keyboard[0]), 2)
        payment_button, support_button = keyboard.inline_keyboard[0]
        self.assertEqual(payment_button.text, "𝗙𝗮𝗺𝗔𝗽𝗽 ₹𝟵𝟵 🟢")
        self.assertEqual(payment_button.callback_data, "payment_method:2:famapp")
        self.assertEqual(support_button.text, "𝗦𝘂𝗽𝗽𝗼𝗿𝘁")
        self.assertEqual(support_button.url, "https://example.com")

    def test_markup_truncates_overlong_labels_to_telegram_limit(self):
        keyboard = UnicodeBoldInlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="A" * 70, callback_data="unchanged")],
        ])

        button = keyboard.inline_keyboard[0][0]
        self.assertEqual(len(button.text), 64)
        self.assertEqual(button.text, "𝗔" * 63 + "…")
        self.assertEqual(button.callback_data, "unchanged")

    def test_admin_keyboard_labels_use_global_formatter(self):
        keyboard = admin_panel_keyboard()

        first_button = keyboard.inline_keyboard[0][0]
        self.assertEqual(first_button.text, "➕ 𝗔𝗱𝗱 𝗣𝗹𝗮𝗻")
        self.assertEqual(first_button.callback_data, "admin_add")

    def test_dynamic_plan_labels_and_footer_buttons_use_unicode_bold(self):
        with patch("keyboards.menu.SUPPORT_GROUP_URL", "https://support.example"):
            keyboard = plans_list_keyboard([
                {
                    "id": 42,
                    "name": "New Plan ⭐",
                    "price": "99",
                    "validity": "30 days",
                },
            ])

        plan_button, support_button, discount_button = [
            button for row in keyboard.inline_keyboard for button in row
        ]
        self.assertEqual(plan_button.text, "𝗡𝗲𝘄 𝗣𝗹𝗮𝗻 ⭐ — ₹𝟵𝟵 / 𝟯𝟬 𝗱𝗮𝘆𝘀")
        self.assertEqual(plan_button.callback_data, "plan:42")
        self.assertEqual(support_button.text, "📞 𝗦𝘂𝗽𝗽𝗼𝗿𝘁")
        self.assertEqual(support_button.url, "https://support.example")
        self.assertEqual(discount_button.text, "🏷️ 𝗚𝗲𝘁 𝗗𝗶𝘀𝗰𝗼𝘂𝗻𝘁")
        self.assertEqual(discount_button.callback_data, "open_refer")

    def test_dynamic_plan_keyboard_omits_support_button_without_url(self):
        with patch("keyboards.menu.SUPPORT_GROUP_URL", ""):
            keyboard = plans_list_keyboard([])

        self.assertEqual(len(keyboard.inline_keyboard), 1)
        self.assertEqual(len(keyboard.inline_keyboard[0]), 1)
        self.assertEqual(
            keyboard.inline_keyboard[0][0].callback_data,
            "open_refer",
        )

    def test_admin_plan_selection_labels_preserve_plan_data_without_package_emoji(self):
        keyboard = admin_plan_list_keyboard(
            [{"id": 42, "name": "New Plan ⭐", "price": "99"}],
            "admin_ep",
        )

        plan_button = keyboard.inline_keyboard[0][0]
        self.assertEqual(plan_button.text, "𝗡𝗲𝘄 𝗣𝗹𝗮𝗻 ⭐ — ₹𝟵𝟵")
        self.assertEqual(plan_button.callback_data, "admin_ep:42")

    def test_stars_plan_selection_labels_preserve_status_without_package_emoji(self):
        keyboard = stars_admin_plan_list_keyboard([
            {
                "id": 42,
                "name": "New Plan ⭐",
                "stars_settings": {
                    "enabled": True,
                    "custom_message": "",
                    "channel_url": "",
                },
            },
        ])

        plan_button = keyboard.inline_keyboard[0][0]
        self.assertEqual(
            plan_button.text,
            "✅ 𝗢𝗡 𝗡𝗲𝘄 𝗣𝗹𝗮𝗻 ⭐ | 𝗠𝘀𝗴: ❌ 𝗨𝗥𝗟: ❌",
        )
        self.assertEqual(plan_button.callback_data, "stars:admin:plan:42")


if __name__ == "__main__":
    unittest.main()
