import unittest

from keyboards.menu import plans_list_keyboard


class PlanSelectionKeyboardTests(unittest.TestCase):
    def test_dynamic_plan_labels_and_footer_buttons_use_unicode_bold(self):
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
        self.assertEqual(plan_button.text, "📦 𝐍𝐞𝐰 𝐏𝐥𝐚𝐧 ⭐ — ₹𝟗𝟗 / 𝟑𝟎 𝐝𝐚𝐲𝐬")
        self.assertEqual(plan_button.callback_data, "plan:42")
        self.assertEqual(support_button.text, "📞 𝐒𝐮𝐩𝐩𝐨𝐫𝐭")
        self.assertEqual(support_button.url, "http://t.me/Sblous")
        self.assertEqual(discount_button.text, "🏷️ 𝐆𝐞𝐭 𝐃𝐢𝐬𝐜𝐨𝐮𝐧𝐭")
        self.assertEqual(discount_button.callback_data, "open_refer")


if __name__ == "__main__":
    unittest.main()
