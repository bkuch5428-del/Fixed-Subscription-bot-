from aiogram.types import InlineKeyboardButton
from aiogram.types import InlineKeyboardMarkup as TelegramInlineKeyboardMarkup

MAX_INLINE_BUTTON_TEXT_LENGTH = 64


def unicode_bold(text: str) -> str:
    """Convert ASCII letters and digits to Mathematical Sans-Serif Bold."""
    bold_characters = (
        "𝗔𝗕𝗖𝗗𝗘𝗙𝗚𝗛𝗜𝗝𝗞𝗟𝗠𝗡𝗢𝗣𝗤𝗥𝗦𝗧𝗨𝗩𝗪𝗫𝗬𝗭"
        "𝗮𝗯𝗰𝗱𝗲𝗳𝗴𝗵𝗶𝗷𝗸𝗹𝗺𝗻𝗼𝗽𝗾𝗿𝘀𝘁𝘂𝘃𝘄𝘅𝘆𝘇"
        "𝟬𝟭𝟮𝟯𝟰𝟱𝟲𝟳𝟴𝟵"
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
