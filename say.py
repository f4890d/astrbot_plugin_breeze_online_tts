"""把回复整理成"能念出来"的样子。

TTS 读到的是字面：`**粗体**` 会念成星号，`（笑）` 会念成括号，
链接会念成一长串英文。这里只做减法，不改意思。
"""
import re

# CQ 码、代码块、图片、链接
_CQ = re.compile(r"\[CQ:[^\]]+\]")
_FENCE = re.compile(r"```.*?```", re.S)
_IMAGE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
_LINK = re.compile(r"\[([^\]]+)\]\([^)]*\)")
_URL = re.compile(r"https?://[^\s<>\"'）)]+")
_INLINE_CODE = re.compile(r"`([^`]*)`")

# markdown 结构符
_HEAD = re.compile(r"(?m)^\s{0,3}#{1,6}\s*")
_QUOTE = re.compile(r"(?m)^\s{0,3}>\s?")
_LIST = re.compile(r"(?m)^\s*(?:[-*+]|\d{1,2}[.、)])\s+")
_EMPH = re.compile(r"\*\*|__|~~|\*|_")

# 表情符号（念不出来，只会变成"笑脸"之类）
_EMOJI = re.compile(
    "[\U0001F000-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF"
    "\U00002B00-\U00002BFF\uFE0F\u200D\u20E3]"
)

_SPACE = re.compile(r"[ \t\u3000]+")
_BREAK = re.compile(r"\s*\n+\s*")

# 收尾：连着重复的标点压成一个
_REPEAT_PUNC = re.compile(r"([，。！？、；：,.!?;:])(?:\s*\1)+")


def speech_text(text: str, max_chars: int = 120) -> str:
    """把一段回复变成适合朗读的一句话。超长时按标点截断。"""
    if not text:
        return ""
    s = str(text)
    s = _CQ.sub("", s)
    s = _FENCE.sub(" ", s)
    s = _IMAGE.sub("", s)
    s = _LINK.sub(r"\1", s)
    s = _URL.sub("", s)
    s = _INLINE_CODE.sub(r"\1", s)
    s = _HEAD.sub("", s)
    s = _QUOTE.sub("", s)
    s = _LIST.sub("", s)
    s = _EMPH.sub("", s)
    s = _EMOJI.sub("", s)
    s = _BREAK.sub("，", s)
    s = _SPACE.sub(" ", s)
    s = _REPEAT_PUNC.sub(r"\1", s)
    s = s.strip(" ，,、;；:：")

    if max_chars > 0 and len(s) > max_chars:
        cut = s[:max_chars]
        # 尽量在标点处断，别把词切一半
        for i in range(len(cut) - 1, max(0, len(cut) - 24), -1):
            if cut[i] in "，。！？、；,.!?;":
                cut = cut[: i + 1]
                break
        s = cut.rstrip()
    return s
