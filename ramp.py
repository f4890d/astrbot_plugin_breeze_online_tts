"""语音概率递增：连续几条都发了文字，下一条发语音的概率慢慢升高；真开口了回到起点。

借鉴 talking_fish 的「概率递增」思路，纯标准库，方便单独跑测试。
"""


def voice_probability(base: float, step: float, misses: int, cap: float = 0.9) -> float:
    """base 起步，每发一条文字加 step，封顶 cap（不超过 1.0）。"""
    base = min(1.0, max(0.0, float(base)))
    step = max(0.0, float(step))
    cap = min(1.0, max(base, cap))
    return min(cap, base + step * max(0, int(misses)))
