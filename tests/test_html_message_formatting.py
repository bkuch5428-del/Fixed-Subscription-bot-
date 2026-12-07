import os
import unittest

os.environ.setdefault("BOT_TOKEN", "test-token")
os.environ.setdefault("ADMIN_IDS", "1")
os.environ.setdefault("MONGODB_URI", "mongodb://localhost:27017")

import handlers.payment as payment  # noqa: E402
import handlers.start as start  # noqa: E402
from reminder_scheduler import (  # noqa: E402
    _DEFAULT_REMINDER_FIRST_MESSAGE,
    _render,
)


class HtmlMessageFormattingTests(unittest.TestCase):
    def test_plan_template_escapes_values_and_preserves_template_html(self):
        rendered = start._render_plan_text({
            "name": "Gold <&>",
            "price": "9 & 1",
            "validity": "30 < days",
            "buy_message": "<b>{plan_name}</b>\n₹{plan_price} / {plan_validity}",
        })

        self.assertEqual(
            rendered,
            "<b>𝗚𝗼𝗹𝗱 &lt;&amp;&gt;</b>\n₹𝟵 &amp; 𝟭 / 𝟯𝟬 &lt; 𝗱𝗮𝘆𝘀",
        )

    def test_plan_template_bolds_visible_text_without_changing_markup_or_urls(self):
        rendered = start._render_plan_text({
            "name": "Monthly",
            "price": "99",
            "validity": "30 days",
            "buy_message": (
                '<a href="https://example.com/Plan">Plan {plan_name}</a> &amp; '
                '₹{plan_price} Visit https://example.com/Plan'
            ),
        })

        self.assertEqual(
            rendered,
            '<a href="https://example.com/Plan">𝗣𝗹𝗮𝗻 𝗠𝗼𝗻𝘁𝗵𝗹𝘆</a> &amp; '
            '₹𝟵𝟵 𝗩𝗶𝘀𝗶𝘁 https://example.com/Plan',
        )

    def test_payment_template_escapes_dynamic_text_but_keeps_html_section(self):
        rendered = payment._format_html_template(
            "<b>Plan:</b> {plan_name}\n{price_section}",
            {
                "plan_name": "Gold <&>",
                "price_section": "<b>Final:</b> ₹9",
            },
            ("price_section",),
        )

        self.assertEqual(
            rendered,
            "<b>Plan:</b> Gold &lt;&amp;&gt;\n<b>Final:</b> ₹9",
        )

    def test_reminder_template_escapes_dynamic_plan_values(self):
        rendered = _render(
            _DEFAULT_REMINDER_FIRST_MESSAGE,
            {
                "plan_name": "Gold <&>",
                "plan_price": "9 & 1",
                "plan_validity": "30 < days",
            },
            _DEFAULT_REMINDER_FIRST_MESSAGE,
        )

        self.assertIn("<b>Gold &lt;&amp;&gt;</b>", rendered)
        self.assertIn("₹9 &amp; 1", rendered)
        self.assertIn("30 &lt; days", rendered)


if __name__ == "__main__":
    unittest.main()
