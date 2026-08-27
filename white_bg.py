# -*- coding: utf-8 -*-
"""把产品图背景替换为纯白。
- series-sh.jpg: 浅灰渐变底 -> 用"背景提亮"法（只把接近白色的像素进一步漂白，不碰深色产品）
- series-kee-w.png: 黑底 -> 用颜色阈值把纯黑/近黑像素替换为白
用法: python white_bg.py preview
       python white_bg.py apply
"""
import os, sys, shutil
import cv2
import numpy as np
from PIL import Image

IMG = r"C:\WORKBUDDY\电商\kee_qy_new\images"
FILES = ["series-sh.jpg", "series-kee-w.png"]

def bleach_light_bg(src, dst):
    """针对浅灰渐变白底：把接近白色的背景像素向纯白方向推，保留产品主体。"""
    im = np.array(Image.open(src).convert("RGB")).astype(np.float32)
    # 计算亮度
    luminance = np.mean(im, axis=2)
    # 背景漂白系数：越亮的像素漂白越多，深色产品几乎不动
    # 当亮度 > 150 时开始漂白，亮度 255 时完全漂白
    alpha = np.clip((luminance - 150) / 105, 0, 1)  # 150->0, 255->1
    # new = old + (255-old)*alpha
    out = im + (255.0 - im) * alpha[:, :, np.newaxis]
    out = np.clip(out, 0, 255).astype(np.uint8)
    Image.fromarray(out).save(dst, quality=95)
    print("[bleach] %s -> %s" % (os.path.basename(src), os.path.basename(dst)))
    return True

def replace_black_bg(src, dst):
    """针对透明底 PNG 但主体带黑底/阴影：用 alpha 通道做前景 mask，形态学开运算去掉边缘阴影，背景替换为白。"""
    a = np.array(Image.open(src).convert("RGBA"))
    h, w = a.shape[:2]
    alpha = a[:, :, 3]
    rgb = a[:, :, :3]
    # 透明背景为 0，其余（产品+阴影）为 255
    mask = (alpha > 0).astype(np.uint8) * 255
    # 形态学开运算：先腐蚀去掉边缘阴影，再膨胀恢复主体；闭运算填补产品内部孔洞
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)
    # mask 外用白色背景填充
    out = rgb.copy()
    out[mask == 0] = [255, 255, 255]
    Image.fromarray(out).save(dst)
    print("[alpha-morph->white] %s -> %s" % (os.path.basename(src), os.path.basename(dst)))
    return True

HANDLERS = {
    "series-sh.jpg": bleach_light_bg,
    "series-kee-w.png": replace_black_bg,
}

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    if mode == "preview":
        out_dir = os.path.join(IMG, "_whitebg_preview")
        os.makedirs(out_dir, exist_ok=True)
        for f in FILES:
            HANDLERS[f](os.path.join(IMG, f), os.path.join(out_dir, f))
        print("预览已生成到 images/_whitebg_preview/")
    elif mode == "apply":
        bak = os.path.join(IMG, "_backup")
        os.makedirs(bak, exist_ok=True)
        for f in FILES:
            src = os.path.join(IMG, f)
            bk = os.path.join(bak, f)
            if not os.path.exists(bk):
                shutil.copy2(src, bk)
            HANDLERS[f](src, src)
        print("已覆盖原图，原图备份在 images/_backup/")

if __name__ == "__main__":
    main()
