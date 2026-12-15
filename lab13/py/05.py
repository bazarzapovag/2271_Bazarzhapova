board = [input() for _ in range(8)]

white = 0
black = 0

for r in range(8):
    for c in range(8):
        if board[r][c] =='w':
            if r > 0 and board[r- 1][c] == '.':
                white += 1
                if r == 6 and board[r -2][c] =='.':
                    white +=1

            if r > 0 and c > 0 and board[r-1][c - 1] =='b':
                white += 1

            if r > 0 and c < 7 and board[r-1][c + 1] == 'b':
                white += 1

        if board[r][c] =='b':
            if r < 7 and board[r + 1][c] == '.':
                black += 1
                if r == 1 and board[r + 2][c] =='.':
                    black += 1

            if r < 7 and c > 0 and board[r +1][c-1] == 'w':
                black += 1

            if r<7 and c<7 and board[r +1][c + 1] == 'w':
                black += 1

print(white,black)
