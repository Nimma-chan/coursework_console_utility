from PIL import Image

def _build_xterm_palette() -> list[tuple[int, int, int]]:
    palette = []
    base = [
        (0, 0, 0), (128, 0, 0), (0, 128, 0), (128, 128, 0),
        (0, 0, 128), (128, 0, 128), (0, 128, 128), (192, 192, 192),
        (128, 128, 128), (255, 0, 0), (0, 255, 0), (255, 255, 0),
        (0, 0, 255), (255, 0, 255), (0, 255, 255), (255, 255, 255),
    ]
    palette.extend(base)

    levels = [0, 95, 135, 175, 215, 255]
    for r in levels:
        for g in levels:
            for b in levels:
                palette.append((r, g, b))

    for i in range(24):
        v = 8 + i * 10
        palette.append((v, v, v))

    return palette

XTERM_PALETTE = _build_xterm_palette()

def _nearest_xterm_index(rgb):
    r, g, b = rgb
    best_i, best_d = 0, 1 << 30
    for i, (pr, pg, pb) in enumerate(XTERM_PALETTE):
        d = (r - pr) ** 2 + (g - pg) ** 2 + (b - pb) ** 2
        if d < best_d:
            best_d, best_i = d, i
    return best_i

def image_to_pixels(filename, target_width=None):
    img = Image.open(filename).convert("RGB")
    w, h = img.size

    if target_width is not None and w > target_width:
        new_h = max(1, round(h * target_width / w))
        img = img.resize((target_width, new_h), Image.LANCZOS)
    w, h = img.size

    pixels = [_nearest_xterm_index(rgb) for rgb in img.getdata()]
    return pixels, w, h

def save_pixels(pixels, width, height, filename="pixels.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"{width} {height}\n")
        f.write(" ".join(format(p, "b") for p in pixels))
    print(f"Записано: {filename} ({width}x{height}, {len(pixels)} пикселей)")

def load_pixels(filename):
    with open(filename, encoding="utf-8") as f:
        header = f.readline().split()
        width, height = int(header[0]), int(header[1])
        data = f.read().split()
    pixels = [int(b, 2) for b in data]
    return pixels, width, height

def pixels_to_image(pixels, width, height, filename="output.png"):
    img = Image.new("RGB", (width, height))
    img.putdata([XTERM_PALETTE[p] for p in pixels])
    img.save(filename)
    print(f"Сохранено изображение: {filename} ({width}x{height})")

def ask_mode():
    while True:
        s = input("Режим: 1 — картинка в pixels.txt, 2 — pixels.txt в картинку: ").strip()
        if s in ("1", "2"):
            return s
        print("Введите 1 или 2.")

def ask_path(prompt):
    while True:
        s = input(prompt).strip()
        if s:
            return s
        print("Имя не может быть пустым.")

if __name__ == "__main__":
    mode = ask_mode()

    if mode == "1":
        src = ask_path("Имя картинки (например, cat.png): ")
        pixels, w, h = image_to_pixels(src, target_width=None)
        save_pixels(pixels, w, h, "pixels.txt")

    else:
        src = ask_path("Имя файла с пикселями (например, pixels.txt): ")
        pixels, w, h = load_pixels(src)
        pixels_to_image(pixels, w, h, "output.png")