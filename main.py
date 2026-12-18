def load_pixels(filename: str) -> list[int]:
    with open(filename, encoding="utf-8") as f:
        data = f.read().split()
    return [int(binary, 2) for binary in data]


def make_matrix(pixels: list[int], width: int) -> list[list[int]]:
    matrix = []
    for i in range(0, len(pixels), width):
        row = pixels[i:i + width]
        if len(row) < width:
            row += [0] * (width - len(row))
        matrix.append(row)
    return matrix


def print_color_picture(matrix: list[list[int]]) -> None:
    for row in matrix:
        line = ""
        for value in row:
            line += f"\033[48;5;{value}m  "
        line += "\033[0m"
        print(line)


if __name__ == "__main__":
    filename = "pixels.txt"
    width = 4

    pixels = load_pixels(filename)
    matrix = make_matrix(pixels, width)

    print(f"Пикселей всего: {len(pixels)}")
    print(f"Размер: {len(matrix[0])}x{len(matrix)}")
    print_color_picture(matrix)