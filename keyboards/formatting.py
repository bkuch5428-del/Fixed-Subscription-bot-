from aiogram.types import InlineKeyboardButton
from aiogram.types import InlineKeyboardMarkup as TelegramInlineKeyboardMarkup

MAX_INLINE_BUTTON_TEXT_LENGTH = 64


def unicode_bold(text: str) -> str:
    """Convert ASCII letters and digits to their Unicode bold-style forms."""
    bold_characters = (
        "𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙"
        "𝐚𝐛𝐜𝐝𝐞𝐟𝐠𝐡𝐢𝐣𝐤𝐥𝐦𝐧𝐨𝐩𝐪𝐫𝐬𝐭𝐮𝐯𝐰𝐱𝐲𝐳"
        "𝟎𝟏𝟐𝟑𝟒𝟓𝟔𝟕𝟖𝟗"
    )
    plain_characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    return text.translate(str.maketrans(plain_characters, bold_characters))


def _format_button_text(text: str) -> str:
    if len(text) > MAX_INLINE_BUTTON_TEXT_LENGTH:
        text = f"{text[:MAX_INLINE_BUTTON_TEXT_LENGTH - 1].rstrip()}…"
    return unicode_bold(text)


class UnicodeBoldInlineKeyboardMarkup(TelegramInlineKeyboardMarkup):
    def __init__(self, *, inline_keyboard: list[list[InlineKeyboardButton]]):
        super().__init__(
            inline_keyboard=[
                [
                    button.model_copy(update={"text": _format_button_text(button.text)})
                    for button in row
                ]
                for row in inline_keyboard
            ]
        )
