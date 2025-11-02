import tkinter as tk
from tkinter import messagebox
import random
import platform
import time

# --- Optional: for sound effects ---
if platform.system() == "Windows":
    import pygame
    pygame.mixer.init()
    try:
        success_sound = pygame.mixer.Sound("sound.wav")
        error_sound = pygame.mixer.Sound("error.wav")
    except:
        success_sound = error_sound = None
else:
    success_sound = error_sound = None

# --- Backtracking Solver ---
def is_valid(board, row, col, num):
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False
    start_row, start_col = (row // 3) * 3, (col // 3) * 3
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False
    return True

def solve(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        if solve(board):
                            return True
                        board[row][col] = 0
                return False
    return True

# --- GUI Class ---
class SudokuSolverGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🧩 Sudoku Solver with Animation")
        self.root.geometry("450x550")
        self.root.resizable(False, False)
        self.root.configure(bg="#1B2430")

        self.entries = [[None for _ in range(9)] for _ in range(9)]

        title = tk.Label(root, text="Sudoku Solver", font=("Helvetica", 22, "bold"),
                         bg="#1B2430", fg="#00ADB5")
        title.pack(pady=15)

        self.canvas = tk.Canvas(root, width=450, height=450, bg="#1B2430", highlightthickness=0)
        self.canvas.pack()

        # Create 9x9 grid
        for i in range(9):
            for j in range(9):
                entry = tk.Entry(self.canvas, width=3, font=("Helvetica", 18),
                                 justify="center", bg="#EEEEEE", fg="#222831")
                entry.grid(row=i, column=j, padx=(0 if j % 3 != 0 else 3),
                           pady=(0 if i % 3 != 0 else 3))
                self.entries[i][j] = entry

        # Buttons
        btn_frame = tk.Frame(root, bg="#1B2430")
        btn_frame.pack(pady=10)

        solve_btn = tk.Button(btn_frame, text="Solve Sudoku", command=self.solve_puzzle,
                              font=("Arial", 14, "bold"), bg="#00ADB5", fg="white", width=14)
        solve_btn.grid(row=0, column=0, padx=10)

        clear_btn = tk.Button(btn_frame, text="Clear Grid", command=self.clear_grid,
                              font=("Arial", 14, "bold"), bg="#FF6B6B", fg="white", width=14)
        clear_btn.grid(row=0, column=1, padx=10)

    # --- Extract grid values ---
    def get_board(self):
        board = []
        for i in range(9):
            row = []
            for j in range(9):
                val = self.entries[i][j].get()
                row.append(int(val) if val.isdigit() else 0)
            board.append(row)
        return board

    # --- Update GUI grid after solving ---
    def update_board(self, board):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)
                if board[i][j] != 0:
                    self.entries[i][j].insert(0, str(board[i][j]))

    # --- Confetti animation ---
    def show_confetti(self):
        colors = ["#FF4C4C", "#4CFF72", "#4C8DFF", "#FFD24C", "#FF66C4"]
        for _ in range(50):
            x = random.randint(0, 450)
            y = random.randint(0, 450)
            size = random.randint(5, 12)
            color = random.choice(colors)
            self.canvas.create_oval(x, y, x + size, y + size, fill=color, outline="")
        self.root.update()
        time.sleep(1)
        self.canvas.delete("all")

    # --- Solve Sudoku using Backtracking ---
    def solve_puzzle(self):
        board = self.get_board()
        if solve(board):
            self.update_board(board)
            if success_sound:
                success_sound.play()
            self.show_confetti()
            messagebox.showinfo("✅ Solved", "Sudoku solved successfully!")
        else:
            if error_sound:
                error_sound.play()
            messagebox.showerror("❌ Error", "This Sudoku puzzle cannot be solved.")

    # --- Clear the grid ---
    def clear_grid(self):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)

# --- Run App ---
if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuSolverGUI(root)
    root.mainloop()
