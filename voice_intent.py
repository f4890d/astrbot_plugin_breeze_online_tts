"""判断主人这一句是不是在要语音。

只做最小判断：宁可漏判（还是按原来的概率随机），不要误判把一大段文字换成语音。
纯标准库，方便单独跑测试。
"""
import re

# 「用语音说」「念给我听」「别打字了」这类直接要声音的说法
_ASK = re.compile(
    r"(用|发|来)?(语音|声音|嗓子)(跟?我)?(说|讲|念|读|聊)"
    r"|念给我听|读给我听|说给我听"
    r"|别打字了|不要打字|不想看字"
    r"|开口(说|讲|念)"
)
# 明确拒绝语音的说法（「还是打字吧」「别发语音」），优先于 _ASK
_REFUSE = re.compile(r"(还是|就)?打字(吧|就好)|别(发|用)?语音|不要语音|不用语音")
# 命令式 /开口 也归为要语音
_SLASH = re.compile(r"^\s*/开口\b")


def wants_voice(text: str) -> bool:
    """这一句是不是明确要语音。空/超长一律 False。"""
    if not isinstance(text, str):
        return False
    s = text.strip()
    if not s or len(s) > 200:
        return False
    if _REFUSE.search(s):
        return False
    return bool(_SLASH.search(s) or _ASK.search(s))
