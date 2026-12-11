
import random
import time


WIDTH = 68
HEIGHT = 16


def create_random_board():
    board = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            row.append(random.randint(0, 1))
        board.append(row)
    return board

FONT = {
    "A": [
        ".###.",
        "#...#",
        "#...#",
        "#####",
        "#...#",
        "#...#",
        "#...#",
    ],
    "I": [
        "#####",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        "#####",
    ],
    "-": [
        ".....",
        ".....",
        ".....",
        "#####",
        ".....",
        ".....",
        ".....",
    ],
    "M": [
        "#...#",
        "##.##",
        "#.#.#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
    ],
    "o": [
        ".....",
        ".....",
        ".###.",
        "#...#",
        "#...#",
        "#...#",
        ".###.",
    ],
    "d": [
        "....#",
        "....#",
        ".####",
        "#...#",
        "#...#",
        "#...#",
        ".####",
    ],
}

def draw_text(board, text, top, left):
    x = left

    for char in text:
        if char == " ":
            x += 3
            continue

        glyph = FONT.get(char)
        if glyph is None:
            x += 6
            continue

        for row_index, row in enumerate(glyph):
            for col_index, pixel in enumerate(row):
                if pixel == "#":
                    y = top + row_index
                    board_x = x + col_index

                    if 0 <= y < HEIGHT and 0 <= board_x < WIDTH:
                        board[y][board_x] = 1

        x += len(glyph[0]) + 1  # glyph width plus one column of spacing

    return board


#print(board)

def create_empty_board():
    return [[0] * WIDTH for _ in range(HEIGHT)]



new_board = create_empty_board()


def show_board(board):
    for row in board:
        line = ""
        for cell in row:
            if cell == 1:
                line += "█"
            else:
                line += "·"
        print(line)

#show_board(board)

# count neighbouts 

def count_neighbors(board, y, x):
    total = 0

    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy == 0 and dx == 0:
                continue

            neighbor_y = (y + dy) % HEIGHT
            neighbor_x = (x + dx) % WIDTH
            total += board[neighbor_y][neighbor_x]

    return total


#print(count_neighbors(board, 0, 0))

def step(board):
    new_board = create_empty_board()

    for y in range(HEIGHT):
        for x in range(WIDTH):
            neighbors = count_neighbors(board, y, x)

            if board[y][x] == 1:
                if neighbors == 2 or neighbors == 3:
                    new_board[y][x] = 1
            else:
                if neighbors == 3:
                    new_board[y][x] = 1

    return new_board


def main():
    #board = create_random_board()
    board = create_empty_board()

    text = "AI-Mod"
    text_width = sum(len(FONT[c][0]) + 1 for c in text if c in FONT) - 1
    left = (WIDTH - text_width) // 2
    top = (HEIGHT - 7) // 2

    draw_text(board, text, top, left)

    show_board(board)
    input("Press Enter to start...")

    for generation in range(50):
        print("\033[H\033[J", end="")  # clear screen
        show_board(board)
        print(f"Generation: {generation + 1}")
        board = step(board)
        time.sleep(0.2)
    
    input("Finished. Press Enter to exit...")

if __name__ == "__main__":
    main()




