import asyncio
import os
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

os.environ.setdefault("BOT_TOKEN", "test-token")
os.environ.setdefault("ADMIN_IDS", "1")
os.environ.setdefault("MONGODB_URI", "mongodb://localhost:27017")

import database as db  # noqa: E402
import handlers.admin as admin  # noqa: E402
import handlers.start as start  # noqa: E402
from keyboards.menu import admin_panel_keyboard, plan_detail_keyboard  # noqa: E402
from stars import is_valid_channel_url  # noqa: E402


def button_labels(keyboard):
    return [button.text for row in keyboard.inline_keyboard for button in row]


class StarsFeatureTests(unittest.TestCase):
    def test_plan_detail_only_shows_stars_button_when_enabled_below_buy_now(self):
        off = plan_detail_keyboard(12)
        on = plan_detail_keyboard(12, stars_enabled=True)

        self.assertEqual(button_labels(off), ["💳 Buy Now", "⬅️ Back"])
        self.assertEqual(button_labels(on), ["💳 Buy Now", "⭐ Pay with Stars", "⬅️ Back"])
        self.assertEqual(on.inline_keyboard[0][0].callback_data, "buy:12")
        self.assertEqual(on.inline_keyboard[1][0].callback_data, "stars:pay:12")
        self.assertEqual(on.inline_keyboard[2][0].callback_data, "back")

    def test_plan_stars_settings_are_defaulted_and_updated_without_replacing_plan(self):
        plan_doc = {"_id": 8, "name": "Monthly", "price": "99", "access_link": "https://t.me/private"}
        plans = SimpleNamespace(
            update_one=AsyncMock(),
            find_one=AsyncMock(return_value=plan_doc),
        )

        async def update():
            with patch.object(db, "_plans", plans):
                result = await db.update_stars_settings(
                    8,
                    custom_message="Join here",
                    channel_url="https://t.me/example",
                )
            return result

        self.assertFalse(db._plan_doc_to_dict(plan_doc)["stars_settings"]["enabled"])
        result = asyncio.run(update())
        plans.update_one.assert_awaited_once_with(
            {"_id": 8},
            {"$set": {
                "stars_settings.custom_message": "Join here",
                "stars_settings.channel_url": "https://t.me/example",
            }},
        )
        self.assertEqual(result["name"], "Monthly")
        self.assertEqual(result["access_link"], "https://t.me/private")

    def test_user_stars_callback_edits_existing_message_with_configured_text_and_url(self):
        message = SimpleNamespace(edit_text=AsyncMock(), answer=AsyncMock())
        call = SimpleNamespace(
            data="stars:pay:8",
            message=message,
            answer=AsyncMock(),
        )
        plan = {
            "id": 8,
            "is_hidden": False,
            "stars_settings": {
                "enabled": True,
                "custom_message": "<b>Admin's message</b> &amp; more",
                "channel_url": "https://t.me/example",
                "button_label": "Join Channel 🥵",
            },
        }

        async def send():
            with patch.object(start, "get_plan", new=AsyncMock(return_value=plan)):
                await start.callback_pay_with_stars(call)

        asyncio.run(send())
        call.answer.assert_awaited_once_with()
        message.answer.assert_not_awaited()
        message.edit_text.assert_awaited_once_with(
            "<b>𝗔𝗱𝗺𝗶𝗻'𝘀 𝗺𝗲𝘀𝘀𝗮𝗴𝗲</b> &amp; 𝗺𝗼𝗿𝗲",
            reply_markup=message.edit_text.await_args.kwargs["reply_markup"],
            parse_mode="HTML",
        )
        keyboard = message.edit_text.await_args.kwargs["reply_markup"]
        button = keyboard.inline_keyboard[0][0]
        self.assertEqual(button.text, "𝗝𝗼𝗶𝗻 𝗖𝗵𝗮𝗻𝗻𝗲𝗹 🥵")
        self.assertEqual(button.url, "https://t.me/example")
        self.assertEqual(keyboard.inline_keyboard[1][0].callback_data, "stars:back:8")

    def test_stars_back_edits_existing_message_to_plan_details(self):
        message = SimpleNamespace(edit_text=AsyncMock(), answer=AsyncMock())
        call = SimpleNamespace(
            data="stars:back:8",
            message=message,
            answer=AsyncMock(),
        )
        plan = {
            "id": 8,
            "name": "Monthly",
            "price": "99",
            "validity": "30 days",
            "buy_message": "Plan: {plan_name}, ₹{plan_price}, {plan_validity}",
            "is_hidden": False,
            "stars_settings": {"enabled": True},
        }

        async def restore():
            with patch.object(start, "get_plan", new=AsyncMock(return_value=plan)):
                await start.callback_stars_back(call)

        asyncio.run(restore())
        call.answer.assert_awaited_once_with()
        message.answer.assert_not_awaited()
        message.edit_text.assert_awaited_once()
        self.assertEqual(
            message.edit_text.await_args.args[0],
            "Plan: Monthly, ₹99, 30 days",
        )
        keyboard = message.edit_text.await_args.kwargs["reply_markup"]
        self.assertEqual(button_labels(keyboard), ["💳 Buy Now", "⭐ Pay with Stars", "⬅️ Back"])

    def test_user_cannot_use_stars_when_plan_setting_is_off(self):
        message = SimpleNamespace(answer=AsyncMock())
        call = SimpleNamespace(
            data="stars:pay:8",
            message=message,
            answer=AsyncMock(),
        )
        plan = {
            "id": 8,
            "is_hidden": False,
            "stars_settings": {
                "enabled": False,
                "custom_message": "Message",
                "channel_url": "https://t.me/example",
                "button_label": "Join Channel 🥵",
            },
        }

        async def send():
            with patch.object(start, "get_plan", new=AsyncMock(return_value=plan)):
                await start.callback_pay_with_stars(call)

        asyncio.run(send())
        message.answer.assert_not_awaited()
        call.answer.assert_awaited_once_with("⚠️ Stars is not configured for this plan.", show_alert=True)

    def test_non_admin_cannot_enable_stars(self):
        call = SimpleNamespace(
            data="stars:admin:enable:8",
            from_user=SimpleNamespace(id=999),
            answer=AsyncMock(),
        )
        with (
            patch.object(admin, "_is_admin", return_value=False),
            patch.object(admin, "update_stars_settings", new=AsyncMock()) as update,
        ):
            asyncio.run(admin.cb_stars_admin_enable(call))

        update.assert_not_awaited()
        call.answer.assert_awaited_once_with("⛔ Unauthorised.", show_alert=True)

    def test_stars_enable_requires_message_and_valid_channel_url(self):
        call = SimpleNamespace(
            data="stars:admin:enable:8",
            from_user=SimpleNamespace(id=1),
            answer=AsyncMock(),
        )
        plan = {
            "id": 8,
            "stars_settings": {
                "enabled": False,
                "custom_message": "Message",
                "channel_url": "",
            },
        }
        with (
            patch.object(admin, "_is_admin", return_value=True),
            patch.object(admin, "get_plan", new=AsyncMock(return_value=plan)),
            patch.object(admin, "update_stars_settings", new=AsyncMock()) as update,
        ):
            asyncio.run(admin.cb_stars_admin_enable(call))

        update.assert_not_awaited()
        call.answer.assert_awaited_once_with(
            "Set a valid HTTP/HTTPS channel URL before enabling Stars.",
            show_alert=True,
        )

    def test_admin_panel_has_stars_option_and_channel_urls_are_validated(self):
        panel_callbacks = [
            button.callback_data
            for row in admin_panel_keyboard().inline_keyboard
            for button in row
        ]
        self.assertIn("stars:admin:open", panel_callbacks)
        self.assertTrue(is_valid_channel_url("https://t.me/+invite-code"))
        self.assertTrue(is_valid_channel_url("http://example.com/channel"))
        self.assertFalse(is_valid_channel_url("javascript:alert(1)"))
        self.assertFalse(is_valid_channel_url("https://"))
        self.assertFalse(is_valid_channel_url("https://example.com/with space"))

    def test_admin_url_edit_changes_only_url_and_preserves_message(self):
        admin._state[1] = {"step": "stars:url", "data": {"plan_id": 8}}
        message = SimpleNamespace(
            from_user=SimpleNamespace(id=1),
            text="https://t.me/example",
            answer=AsyncMock(),
        )
        saved_plan = {
            "id": 8,
            "name": "Monthly",
            "stars_settings": {
                "enabled": False,
                "custom_message": "Existing message",
                "channel_url": "https://t.me/example",
                "button_label": "Join Channel 🥵",
            },
        }
        with (
            patch.object(admin, "_is_admin", return_value=True),
            patch.object(admin, "update_stars_settings", new=AsyncMock(return_value=saved_plan)) as update,
        ):
            asyncio.run(admin._save_stars_input(message, "url"))

        update.assert_awaited_once_with(8, channel_url="https://t.me/example")
        self.assertNotIn(1, admin._state)
        self.assertIn("Monthly", message.answer.await_args.args[0])
        self.assertIn("Existing message", message.answer.await_args.args[0])
        self.assertIn("https://t.me/example", message.answer.await_args.args[0])


if __name__ == "__main__":
    unittest.main()
