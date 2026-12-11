#!/usr/bin/env python3
"""Sliding Puzzle — solve the classic 8-puzzle (3x3) by sliding tiles.

Features: guaranteed-solvable shuffle (built from random legal moves),
WASD sliding, move counter, win detection, optional 4x4 mode.
Run:  python3 sliding_puzzle_game.py
"""
import argparse
import random
import sys

DIRS = {"w": (-1, 0), "a": (0, -1), "s": (1, 0), "d": (0, 1)}


def solved_board(size):
    board = [[r * size + c + 1 for c in range(size)] for r in range(size)]
    board[size - 1][size - 1] = 0
    return board


def shuffle(board, size, moves=60):
    blank = (size - 1, size - 1)
    last = None
    for _ in range(moves):
        options = []
        for key, (dr, dc) in DIRS.items():
            nr, nc = blank[0] + dr, blank[1] + dc
            if 0 <= nr < size and 0 <= nc < size and (nr, nc) != last:
                options.append(((nr, nc), key))
        (nr, nc), _ = random.choice(options)
        board[blank[0]][blank[1]], board[nr][nc] = board[nr][nc], board[blank[0]][blank[1]]
        last, blank = blank, (nr, nc)
    return board, blank


def render(board, size, moves):
    print(f"\nMoves: {moves}  (slide a tile into the empty space with W/A/S/D, q to quit)")
    print("+" + "----+" * size)
    for row in board:
        print("|" + "|".join(f"{v:^4}" if v else "    " for v in row) + "|")
        print("+" + "----+" * size)


def main():
    parser = argparse.ArgumentParser(description="Sliding Puzzle — slide the tiles back into order 1-8.")
    parser.add_argument("--size", type=int, choices=[3, 4], default=3, help="Board size: 3 or 4 (default: 3)")
    parser.add_argument("--seed", type=int, default=None, help="Random seed for a fixed shuffle")
    args = parser.parse_args()
    if args.seed is not None:
        random.seed(args.seed)
    size = args.size
    board, blank = shuffle(solved_board(size), size)
    moves = 0
    print(f"=== SLIDING PUZZLE ({size}x{size}) ===")
    print("Slide tiles into the empty space. Goal: 1 2 3 / 4 5 6 / 7 8 (blank).")
    print("W slides the tile below up, S slides the tile above down, A/D slide sideways.")
    while board != solved_board(size):
        render(board, size, moves)
        try:
            raw = input("Slide (W/A/S/D): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nGame aborted.")
            return
        if raw in ("q", "quit"):
            print("Thanks for playing!")
            return
        if raw not in DIRS:
            print("Use W, A, S or D.")
            continue
        dr, dc = DIRS[raw]
        nr, nc = blank[0] + dr, blank[1] + dc
        if not (0 <= nr < size and 0 <= nc < size):
            print("Nothing to slide that way!")
            continue
        board[blank[0]][blank[1]], board[nr][nc] = board[nr][nc], board[blank[0]][blank[1]]
        blank = (nr, nc)
        moves += 1
    render(board, size, moves)
    print(f"\n🏆 Solved in {moves} moves! Well done!")


if __name__ == "__main__":
    main()
