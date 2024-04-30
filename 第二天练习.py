import numpy as np

# 扫描线算法填充椭圆的函数
def ellipse_scanline_fill(canvas, cx, cy, rx, ry):
    width = len(canvas[0])
    height = len(canvas)
    
    for y in range(height):
        for x in range(width):
            if (((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1):
                canvas[y][x] = 1

# 创建一个30x30的画布
canvas = np.zeros((30, 30), dtype=int)

# 椭圆参数
cx = 15  # 中心点 x 坐标
cy = 15  # 中心点 y 坐标
rx = 10  # x 轴半径
ry = 5   # y 轴半径

# 使用扫描线算法填充椭圆
ellipse_scanline_fill(canvas, cx, cy, rx, ry)

# 打印绘制结果
for row in canvas:
    for val in row:
        if val == 1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
