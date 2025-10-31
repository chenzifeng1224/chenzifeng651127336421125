import pandas as pd

data = {
    "中文": [
        "向右", "向左", "循环", "闪烁", "呼吸", "静止",
        "往右", "往左", "连续", "闪灼", "渐变", "静态",
        "左到右", "右到左", "重复", "闪动", "渐明渐暗", "固定",
        "左往右", "右往左", "往复", "闪耀", "过渡", "恒定",
        "向前", "向后", "", "闪光", "平滑",
        "向下", "向上", "", "频闪", "律动",
        "往下", "往上", "", "跳动", "",
        "滚动", "", "", "一闪一闪", "",
        "跑马灯", "", "", "闪", "",
        "", "", "交替", "", ""
    ],
    "English": [
        "Right", "Left", "Loop", "Blink", "Breathing", "Static",
        "To right", "To left", "Continuous", "Flicker", "Gradient", "Static state",
        "Left to right", "Right to left", "Repeat", "Flash", "Fade in and out", "Fixed",
        "From left to right", "From right to left", "Reciprocating", "Shine", "Transition", "Constant",
        "Forward", "Backward", "", "Flash light", "Smooth",
        "Downward", "Upward", "", "Strobe", "Rhythm",
        "Down", "Up", "", "Pulse", "",
        "Scroll", "", "", "Twinkle", "",
        "Marquee", "", "", "Flash", "",
        "", "", "Alternate", "", ""
    ]
}

df = pd.DataFrame(data)
df.to_excel("translation_table.xlsx", index=False, encoding='utf-8')