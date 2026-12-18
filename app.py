def show(board):
    print()
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---+---+---")
    print()


def winner(board):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    ]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] in "XO":
            return board[a]
    return None


def play():
    board = [str(i) for i in range(1, 10)]
    turn = "X"

    print("🐳 XO Game - Docker-la run aagudhu!")

    while True:
        show(board)
        move = input(f"{turn}-oda turn. Number (1-9) podunga: ")

        if not move.isdigit() or not 1 <= int(move) <= 9:
            print("❌ 1 to 9 number mattum podunga!")
            continue

        pos = int(move) - 1
        if board[pos] in "XO":
            print("❌ Andha box already fill aayiduchu!")
            continue

        board[pos] = turn

        if winner(board):
            show(board)
            print(f"🎉 {turn} jeyichiduchu!")
            break

        if all(cell in "XO" for cell in board):
            show(board)
            print("🤝 Draw!")
            break

        turn = "O" if turn == "X" else "X"


while True:
    play()
    again = input("Innoru game? (y/n): ")
    if again.lower() != "y":
        print("Bye! 👋")
        break
