import random
import tkinter as tk
from tkinter import messagebox

EMPTY = ""
PLAYER_X = "X"
PLAYER_O = "O"


class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Крестики-нолики")
        self.root.resizable(False, False)
        self.root.configure(bg="#202124")

        self.board = [EMPTY] * 9
        self.current_player = PLAYER_X
        self.game_over = False

        # Режимы:
        # "bot" — игрок против компьютера
        # "pvp" — два игрока за одним компьютером
        self.mode = "bot"

        # Уровни сложности бота:
        # "easy" — лёгкий, случайные ходы
        # "normal" — средний, старается выиграть и блокировать игрока
        # "hard" — сложный, использует алгоритм minimax
        self.difficulty = "normal"

        self.score_x = 0
        self.score_o = 0
        self.score_draw = 0

        self.create_widgets()
        self.update_status()

    def create_widgets(self):
        title = tk.Label(
            self.root,
            text="Крестики-нолики",
            font=("Arial", 24, "bold"),
            bg="#202124",
            fg="#ffffff"
        )
        title.grid(row=0, column=0, columnspan=3, pady=(15, 5))

        self.status_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 14),
            bg="#202124",
            fg="#fbbc04"
        )
        self.status_label.grid(row=1, column=0, columnspan=3, pady=5)

        self.score_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 12),
            bg="#202124",
            fg="#dfe1e5"
        )
        self.score_label.grid(row=2, column=0, columnspan=3, pady=(0, 10))

        self.buttons = []
        for i in range(9):
            button = tk.Button(
                self.root,
                text="",
                font=("Arial", 34, "bold"),
                width=4,
                height=2,
                bg="#303134",
                fg="#ffffff",
                activebackground="#3c4043",
                activeforeground="#ffffff",
                relief="flat",
                command=lambda index=i: self.player_move(index)
            )
            button.grid(row=3 + i // 3, column=i % 3, padx=5, pady=5)
            self.buttons.append(button)

        self.mode_button = tk.Button(
            self.root,
            text="Режим: против бота",
            font=("Arial", 12),
            bg="#8ab4f8",
            fg="#000000",
            activebackground="#aecbfa",
            relief="flat",
            command=self.toggle_mode
        )
        self.mode_button.grid(row=6, column=0, columnspan=3, sticky="we", padx=15, pady=(15, 5))

        self.difficulty_button = tk.Button(
            self.root,
            text="Сложность: средняя",
            font=("Arial", 12),
            bg="#fbbc04",
            fg="#000000",
            activebackground="#fdd663",
            relief="flat",
            command=self.change_difficulty
        )
        self.difficulty_button.grid(row=7, column=0, columnspan=3, sticky="we", padx=15, pady=5)

        self.new_game_button = tk.Button(
            self.root,
            text="Новая игра",
            font=("Arial", 12, "bold"),
            bg="#34a853",
            fg="#ffffff",
            activebackground="#46bd63",
            relief="flat",
            command=self.new_game
        )
        self.new_game_button.grid(row=8, column=0, columnspan=3, sticky="we", padx=15, pady=5)

        self.reset_score_button = tk.Button(
            self.root,
            text="Сбросить счёт",
            font=("Arial", 12),
            bg="#ea4335",
            fg="#ffffff",
            activebackground="#f28b82",
            relief="flat",
            command=self.reset_score
        )
        self.reset_score_button.grid(row=9, column=0, columnspan=3, sticky="we", padx=15, pady=(5, 15))

    def player_move(self, index):
        if self.game_over:
            return

        if self.board[index] != EMPTY:
            return

        # В режиме против бота игрок ходит только за X.
        # За O ход делает компьютер.
        if self.mode == "bot" and self.current_player == PLAYER_O:
            return

        self.make_move(index, self.current_player)

        winner = self.check_winner()
        if winner or self.is_draw():
            self.finish_game(winner)
            return

        self.switch_player()
        self.update_status()

        if self.mode == "bot" and self.current_player == PLAYER_O:
            self.root.after(400, self.bot_move)

    def bot_move(self):
        if self.game_over:
            return

        index = self.get_bot_move()
        if index is not None:
            self.make_move(index, PLAYER_O)

        winner = self.check_winner()
        if winner or self.is_draw():
            self.finish_game(winner)
            return

        self.switch_player()
        self.update_status()

    def make_move(self, index, player):
        self.board[index] = player
        self.buttons[index].config(
            text=player,
            fg="#8ab4f8" if player == PLAYER_X else "#f28b82",
            state="disabled"
        )

    def switch_player(self):
        self.current_player = PLAYER_O if self.current_player == PLAYER_X else PLAYER_X

    def get_winning_combinations(self):
        return [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]

    def check_winner(self):
        for a, b, c in self.get_winning_combinations():
            if self.board[a] == self.board[b] == self.board[c] != EMPTY:
                self.highlight_winner(a, b, c)
                return self.board[a]

        return None

    def check_winner_for_board(self, board):
        """Проверка победителя без изменения интерфейса."""
        for a, b, c in self.get_winning_combinations():
            if board[a] == board[b] == board[c] != EMPTY:
                return board[a]
        return None

    def highlight_winner(self, a, b, c):
        for index in (a, b, c):
            self.buttons[index].config(bg="#188038", fg="#ffffff")

    def is_draw(self):
        return EMPTY not in self.board

    def finish_game(self, winner):
        self.game_over = True

        for button in self.buttons:
            button.config(state="disabled")

        if winner == PLAYER_X:
            self.score_x += 1
            self.status_label.config(text="Победил X!")
            if self.mode == "bot":
                messagebox.showinfo("Игра окончена", "Вы победили!")
            else:
                messagebox.showinfo("Игра окончена", "Победил игрок X!")
        elif winner == PLAYER_O:
            self.score_o += 1
            if self.mode == "bot":
                self.status_label.config(text="Победил бот O!")
                messagebox.showinfo("Игра окончена", "Победил бот O!")
            else:
                self.status_label.config(text="Победил O!")
                messagebox.showinfo("Игра окончена", "Победил игрок O!")
        else:
            self.score_draw += 1
            self.status_label.config(text="Ничья!")
            messagebox.showinfo("Игра окончена", "Ничья!")

        self.update_score()

    # -------------------- ЛОГИКА БОТА --------------------

    def get_bot_move(self):
        if self.difficulty == "easy":
            return self.get_easy_bot_move()
        elif self.difficulty == "normal":
            return self.get_normal_bot_move()
        else:
            return self.get_hard_bot_move()

    def get_empty_cells(self, board=None):
        if board is None:
            board = self.board
        return [index for index in range(9) if board[index] == EMPTY]

    def get_easy_bot_move(self):
        """Лёгкий бот: ходит случайно."""
        empty_cells = self.get_empty_cells()
        if not empty_cells:
            return None
        return random.choice(empty_cells)

    def get_normal_bot_move(self):
        """
        Средний бот:
        1. Если может выиграть — выигрывает.
        2. Если игрок может выиграть — блокирует.
        3. Берёт центр.
        4. Берёт угол.
        5. Иначе ходит в любую свободную клетку.
        """
        winning_move = self.find_winning_move(self.board, PLAYER_O)
        if winning_move is not None:
            return winning_move

        blocking_move = self.find_winning_move(self.board, PLAYER_X)
        if blocking_move is not None:
            return blocking_move

        if self.board[4] == EMPTY:
            return 4

        empty_corners = [index for index in [0, 2, 6, 8] if self.board[index] == EMPTY]
        if empty_corners:
            return random.choice(empty_corners)

        empty_cells = self.get_empty_cells()
        if empty_cells:
            return random.choice(empty_cells)

        return None

    def get_hard_bot_move(self):
        """Сложный бот: использует minimax и играет почти идеально."""
        best_score = -1000
        best_moves = []

        for move in self.get_empty_cells():
            self.board[move] = PLAYER_O
            score = self.minimax(self.board, is_maximizing=False, depth=0)
            self.board[move] = EMPTY

            if score > best_score:
                best_score = score
                best_moves = [move]
            elif score == best_score:
                best_moves.append(move)

        if best_moves:
            return random.choice(best_moves)
        return None

    def minimax(self, board, is_maximizing, depth):
        winner = self.check_winner_for_board(board)

        if winner == PLAYER_O:
            return 10 - depth
        if winner == PLAYER_X:
            return depth - 10
        if EMPTY not in board:
            return 0

        if is_maximizing:
            best_score = -1000
            for move in self.get_empty_cells(board):
                board[move] = PLAYER_O
                score = self.minimax(board, False, depth + 1)
                board[move] = EMPTY
                best_score = max(best_score, score)
            return best_score
        else:
            best_score = 1000
            for move in self.get_empty_cells(board):
                board[move] = PLAYER_X
                score = self.minimax(board, True, depth + 1)
                board[move] = EMPTY
                best_score = min(best_score, score)
            return best_score

    def find_winning_move(self, board, player):
        for index in range(9):
            if board[index] == EMPTY:
                board[index] = player
                winner = self.check_winner_for_board(board)
                board[index] = EMPTY

                if winner == player:
                    return index

        return None

    # -------------------- КНОПКИ И СТАТУС --------------------

    def toggle_mode(self):
        if self.mode == "bot":
            self.mode = "pvp"
            self.mode_button.config(text="Режим: 2 игрока")
            self.difficulty_button.config(state="disabled", text="Сложность: недоступна")
        else:
            self.mode = "bot"
            self.mode_button.config(text="Режим: против бота")
            self.difficulty_button.config(state="normal")
            self.update_difficulty_button_text()

        self.new_game()

    def change_difficulty(self):
        if self.mode != "bot":
            return

        if self.difficulty == "easy":
            self.difficulty = "normal"
        elif self.difficulty == "normal":
            self.difficulty = "hard"
        else:
            self.difficulty = "easy"

        self.update_difficulty_button_text()
        self.new_game()

    def update_difficulty_button_text(self):
        names = {
            "easy": "лёгкая",
            "normal": "средняя",
            "hard": "сложная"
        }
        self.difficulty_button.config(text=f"Сложность: {names[self.difficulty]}")

    def new_game(self):
        self.board = [EMPTY] * 9
        self.current_player = PLAYER_X
        self.game_over = False

        for button in self.buttons:
            button.config(
                text="",
                bg="#303134",
                fg="#ffffff",
                state="normal"
            )

        self.update_status()
        self.update_score()

    def reset_score(self):
        self.score_x = 0
        self.score_o = 0
        self.score_draw = 0
        self.update_score()

    def update_status(self):
        if self.mode == "bot":
            if self.current_player == PLAYER_X:
                self.status_label.config(text="Ваш ход: X")
            else:
                self.status_label.config(text="Ход бота: O")
        else:
            self.status_label.config(text=f"Ход игрока: {self.current_player}")

        self.update_score()

    def update_score(self):
        if self.mode == "bot":
            difficulty_names = {
                "easy": "лёгкая",
                "normal": "средняя",
                "hard": "сложная"
            }
            text = (
                f"Счёт: вы X — {self.score_x} | бот O — {self.score_o} | "
                f"ничьи — {self.score_draw} | {difficulty_names[self.difficulty]}"
            )
        else:
            text = f"Счёт: X — {self.score_x} | O — {self.score_o} | ничьи — {self.score_draw}"

        self.score_label.config(text=text)


def main():
    root = tk.Tk()
    TicTacToeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
