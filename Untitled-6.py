def block_correct(sudoku: list, row_no: int, column_no: int):
    block_height = row_no
    block = []
    while block_height < row_no + 3:
        block_length = column_no
        while block_length < column_no + 3:
            block.append(sudoku[block_height][block_length])
            block_length += 1
        block_height += 1
    check_number = 1
    true_false = True
    while check_number < 10:
        check_counter = 0
        for item in block:
            if item == check_number:
                check_counter += 1
        if check_counter <= 1:
            check_number +=1
            continue
        if check_counter > 1:
            true_false = False
            break
    return true_false
    


sudoku = [
  [9, 0, 0, 0, 8, 0, 3, 0, 0],
  [2, 0, 0, 2, 5, 0, 7, 0, 0],
  [0, 2, 0, 3, 0, 0, 0, 0, 4],
  [2, 9, 4, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 7, 3, 0, 5, 6, 0],
  [7, 0, 5, 0, 6, 0, 4, 0, 0],
  [0, 0, 7, 8, 0, 3, 9, 0, 0],
  [0, 0, 1, 0, 0, 0, 0, 0, 3],
  [3, 0, 0, 0, 0, 0, 0, 0, 2]
]


print(block_correct(sudoku, 0, 0))
print(block_correct(sudoku, 1, 2))