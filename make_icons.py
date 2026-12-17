# يولّد أيقونات التطبيق من icon.png ويضعها في مشروع أندرويد
from PIL import Image
import os

RES = "android/app/src/main/res"
src = Image.open("icon.png").convert("RGBA")

legacy = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
foreground = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}

for d in legacy:
    folder = os.path.join(RES, "mipmap-" + d)
    os.makedirs(folder, exist_ok=True)
    img = src.resize((legacy[d], legacy[d]), Image.LANCZOS)
    img.save(os.path.join(folder, "ic_launcher.png"))
    img.save(os.path.join(folder, "ic_launcher_round.png"))
    size = foreground[d]
    logo = int(size * 0.64)
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.paste(src.resize((logo, logo), Image.LANCZOS), ((size - logo) // 2, (size - logo) // 2))
    canvas.save(os.path.join(folder, "ic_launcher_foreground.png"))

print("icons done")
