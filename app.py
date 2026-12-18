from flask import Flask, request
import os

app = Flask(__name__)

WINS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


def winner(board):
    for a, b, c in WINS:
        if board[a] != "_" and board[a] == board[b] == board[c]:
            return board[a]
    return None


@app.route("/")
def home():
    board = request.args.get("b", "_" * 9)
    if len(board) != 9 or any(c not in "XO_" for c in board):
        board = "_" * 9

    win = winner(board)
    turn = "X" if board.count("X") == board.count("O") else "O"

    if win:
        status = f"🎉 {win} jeyichiduchu!"
    elif "_" not in board:
        status = "🤝 Draw!"
    else:
        status = f"{turn}-oda turn"

    cells = ""
    for i, c in enumerate(board):
        if c == "_" and not win:
            new_board = board[:i] + turn + board[i + 1:]
            cells += f'<a class="cell" href="/?b={new_board}"></a>'
        else:
            cells += f'<div class="cell {c}">{"" if c == "_" else c}</div>'

    return f"""
    <html>
    <head>
      <title>XO Game 🐳</title>
      <style>
        body {{ font-family: Arial; background: #0f172a; color: white;
               text-align: center; margin-top: 40px; }}
        .board {{ display: grid; grid-template-columns: repeat(3, 100px);
                 gap: 8px; justify-content: center; }}
        .cell {{ width: 100px; height: 100px; background: #1e293b;
                border-radius: 10px; font-size: 50px; font-weight: bold;
                display: flex; align-items: center; justify-content: center;
                text-decoration: none; }}
        a.cell:hover {{ background: #334155; }}
        .X {{ color: #38bdf8; }}
        .O {{ color: #f472b6; }}
        .btn {{ display: inline-block; margin-top: 20px; padding: 10px 25px;
               background: #2563eb; color: white; border-radius: 8px;
               text-decoration: none; }}
      </style>
    </head>
    <body>
      <h1>❌ XO Game ⭕</h1>
      <p>Running inside Docker 🐳</p>
      <h2>{status}</h2>
      <div class="board">{cells}</div>
      <a class="btn" href="/">Restart</a>
    </body>
    </html>
    """


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
