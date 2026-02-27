def who_won(game_board: list):
    counter1 = 0
    counter2 = 0
    winner = 0
    for row in game_board:
        for item in row:
            if item == 1:
                counter1 += 1
            elif item == 2:
                counter2 += 1
    if counter1 > counter2:
        winner = 1
    elif counter2 > counter1:
        winner = 2
    elif counter1 == counter2:
        winner = 0
    
    return winner 
    




if __name__ == "__main__":
    game_board = [1, 0, 1, 1], [2, 2, 0, 2], [2, 1, 1, 2], [1, 1, 2, 2]
    print(who_won(game_board))
    
    