# -*- coding: utf-8 -*-
"""Breeze 在线语音纯函数自测（不依赖 AstrBot）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ramp import voice_probability
from say import speech_text
from voice_intent import wants_voice

need = "（念稿）"
cases = [
    ("**粗体**和`代码`", "粗体和代码"),
    ("看这个![图](x.png)和[链接](https://a.b/c)", "看这个和链接"),
    ("```py\nprint(1)\n```后面", " 后面".strip()),
    ("你好😀[CQ:image,file=a.jpg]呀", "你好呀"),
    ("第一行\n第二行", "第一行，第二行"),
    ("我今天很开心，真的！", "我今天很开心，真的！"),
    ("这是一句很长很长的话" * 20, None),  # 超长会被截到 max_chars 以内
    ("", ""),
]
ok = fail = 0
for raw, want in cases:
    got = speech_text(raw, max_chars=120)
    if want is None:
        good = 0 < len(got) <= 120
    else:
        good = got == want
    print(("PASS" if good else "FAIL"), repr(raw)[:30], "->", repr(got)[:60])
    ok += good
    fail += not good

intent = [
    ("用语音跟我说", True),
    ("念给我听", True),
    ("别打字了", True),
    ("/开口 你好", True),
    ("还是打字吧", False),
    ("别发语音了", False),
    ("今天天气不错", False),
    ("", False),
]
for raw, want in intent:
    got = wants_voice(raw)
    good = got == want
    print(("PASS" if good else "FAIL"), repr(raw), "->", got)
    ok += good
    fail += not good

prob = [
    ((0.33, 0.05, 0), 0.33),
    ((0.33, 0.05, 2), 0.43),
    ((0.33, 0.05, 100), 0.9),
    ((1.0, 0.05, 0), 1.0),
    ((-0.5, 0.1, 0), 0.0),
    ((0.2, 0.0, 5), 0.2),
]
for args, want in prob:
    got = voice_probability(*args)
    good = abs(got - want) < 1e-9
    print(("PASS" if good else "FAIL"), args, "->", got)
    ok += good
    fail += not good

print(f"ALL {'OK' if fail == 0 else 'FAILED'} ok={ok} fail={fail}")
sys.exit(0 if fail == 0 else 1)
