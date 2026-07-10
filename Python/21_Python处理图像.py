"""
    1. 颜色：红、绿、蓝三原色,RGB值或RGBA值（其中A表示Alpha通道，决定了透过这个图像的像素，也就是透明度）
            名称                RGB值
        White(白)          (255,255,255)
        Green(绿)          (0,255,0)
        Gray(灰)             (128,128,128)
        Black(黑)           (0,0,0)
        Red(红)             (255,0,0)
        Blue(蓝)             (0,0,255)
        Yellow(黄)          (255,255,0)
        Purple(紫)          (128,255,128)

    2. 像素：对于一个由数字序列表示的图像来说，最小的单位就是图像上单一颜色的小方格，
            这些小方格都有一个明确的位置和被分配的色彩数值，而这些一小方格的颜色和位置决定了该图像最终呈现出来的样子，
            他们是不可分割的单位，我们通常称之为像素（pixel）。每一个图像都包含了一定量的像素，这些像素决定图像在屏幕上所呈现的大小。

"""

# 用Pillow处理图像
from PIL import Image

# 读取图像获得Image对象
image = Image.open('Python/Other/TCP+3-4.png')
# 通过Image对象的format属性获得图像的格式
print(image.format)
# 通过Image对象的size属性获得图像的尺寸
print(image.size)
# 通过Image对象的mode属性获得图像的模式
print(image.mode)
# 通过Image对象的show方法显示图像
image.show()


# 通过Image对象的crop方法指定裁剪区域剪裁图像
image.crop((80, 20, 310, 360)).show()


# 生成缩略图
# 通过Image对象的thumbnail方法生成指定尺寸的缩略图
image.thumbnail((128, 128))
image.show()


# 缩放和粘贴图像
# 读取照片获得Image对象
image_tcp = Image.open('Python/Other/py.png')
image_system = Image.open('Python/Other/TCP+3-4.png')
# 裁剪
image_tcp1 = image_tcp.crop((80, 20, 310, 360))
width, height = image_tcp1.size
# 使用Image对象的 resize 方法修改图像的尺寸
# 使用Image对象的 paste 方法将裁剪的图片粘贴到另一张图片上
image_system.paste(image_tcp1.resize((int(width/1.5), int(height/1.5))), (172, 40))
image_system.show()


# 旋转和翻转
image = Image.open('Python/Other/py.png')
# 使用Image对象的rotate方法实现图像旋转
image.rotate(45).show()
# 使用Image对象的transpose方法实现图像翻转
# Image.FLIP_TOP_BOTTOM 垂直翻转
# Image.FLIP_LEFT_RIGHT 水平翻转
image.transpose(Image.FLIP_TOP_BOTTOM).show()


# 操作像素
for x in range(80, 310):
    for y in range(20, 360):
        # 通过Image对象的 putpixel 方法修改图像指定像素点
        image.putpixel((x, y), (128, 128, 128))
image.show()


# 滤镜效果

from PIL import ImageFilter

# 使用Image对象的filter方法对图像进行滤镜处理
# ImageFilter模块包含了诸多预设的滤镜也可以自定义滤镜
image.filter(ImageFilter.CONTOUR).show()



"""
    使用Pillow绘图

    Pillow中有一个名为 ImageDraw 的模块，该模块的 Dram 函数会返回一个 ImageDraw 对象，
    通过 ImageDraw 对象的 arc、line、rectangle、ellipse、polygon等方法
    可以在图像上绘制出圆弧、线条、矩形、椭圆、多边形等形状，也可以通过该对象的 text 方法在图像上添加文字
"""
import random
from PIL import Image, ImageDraw, ImageFont


def random_color():
    """生成随机颜色"""
    red = random.randint(0, 255)
    green = random.randint(0, 255)
    blue = random.randint(0, 255)
    return red, green, blue


width, height = 800, 600
# 创建一个 800*600 的图像，背景色为白色
image = Image.new(mode="RGB", size=(width, height), color=(255, 255, 255))
# 创建一个ImageDraw对象
drawer = ImageDraw.Draw(image)
# 通过指定字体和大小获得ImageFont对象
font = ImageFont.truetype('Python/Other/MapleMono-Light.ttf', 32)
# 通过ImageDraw对象的text方法回执文字
drawer.text((300, 50), 'Hello, world!', fill=(255, 0, 0), font=font)
# 通过ImageDraw对象的line方法绘制两条对角直线
drawer.line((0, 0, width, height), fill=(0, 0, 255), width=2)
drawer.line((width, 0, 0, height), fill=(0, 0, 255), width=2)
xy = width // 2 - 60, height // 2 - 60, width // 2 + 60, height // 2 + 60,
# 通过ImageDraw对象的rectangle方法绘制矩形
drawer.rectangle(xy, outline=(255, 0, 0), width=2)
# 通过ImageDraw对象的ellipse方法绘制椭圆
for i in range(4):
    left, top, right, bottom = 150 + i * 120, 220, 310 + i * 120, 380
    drawer.ellipse((left, top, right, bottom), outline=random_color(), width=8)
# 显示图像
image.show()
# 保存图像
image.save('Python/Other/result.png')