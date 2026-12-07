import html
import re
from html.parser import HTMLParser

from aiogram.types import InlineKeyboardButton
from aiogram.types import InlineKeyboardMarkup as TelegramInlineKeyboardMarkup

MAX_INLINE_BUTTON_TEXT_LENGTH = 64
_URL_PATTERN = re.compile(
    r"(?i)(?:https?://|tg://|www\.)[^\s<>]+|"
    r"\b(?:[a-z0-9-]+\.)+[a-z]{2,}(?:/[^\s<>]*)?"
)


def _unicode_bold_visible_text(text: str) -> str:
    parts: list[str] = []
    start = 0
    for match in _URL_PATTERN.finditer(text):
        parts.append(unicode_bold(text[start:match.start()]))
        parts.append(match.group())
        start = match.end()
    parts.append(unicode_bold(text[start:]))
    return "".join(parts)


class _UnicodeBoldHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        self.parts.append(html.escape(_unicode_bold_visible_text(data), quote=False))

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.parts.append(self.get_starttag_text())

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.parts.append(self.get_starttag_text())

    def handle_endtag(self, tag: str) -> None:
        self.parts.append(f"</{tag}>")

    def handle_comment(self, data: str) -> None:
        self.parts.append(f"<!--{data}-->")

    def handle_decl(self, decl: str) -> None:
        self.parts.append(f"<!{decl}>")

    def handle_pi(self, data: str) -> None:
        self.parts.append(f"<?{data}>")


def unicode_bold(text: str) -> str:
    """Convert ASCII letters and digits to Mathematical Sans-Serif Bold."""
    bold_characters = (
        "𝗔𝗕𝗖𝗗𝗘𝗙𝗚𝗛𝗜𝗝𝗞𝗟𝗠𝗡𝗢𝗣𝗤𝗥𝗦𝗧𝗨𝗩𝗪𝗫𝗬𝗭"
        "𝗮𝗯𝗰𝗱𝗲𝗳𝗴𝗵𝗶𝗷𝗸𝗹𝗺𝗻𝗼𝗽𝗾𝗿𝘀𝘁𝘂𝘃𝘄𝘅𝘆𝘇"
        "𝟬𝟭𝟮𝟯𝟰𝟱𝟲𝟳𝟴𝟵"
    )
    plain_characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    return text.translate(str.maketrans(plain_characters, bold_characters))


def unicode_bold_html(text: str) -> str:
    """Convert visible HTML text to Mathematical Sans-Serif Bold, preserving markup."""
    parser = _UnicodeBoldHTMLParser()
    parser.feed(text)
    parser.close()
    return "".join(parser.parts)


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
