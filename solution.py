with open("puzzle_input.txt") as fp:
    final_result = 0
    number_of_lines = 0
    for line in fp:
        number_of_lines = number_of_lines + 1
        line = line.replace(' ', '').replace('\n', '')
        line_list = [int(i) for i in line]
        result = None
        result_sum, index = 0, 0
        for x in line_list:
            result_sum = result_sum + x
            index = index + 1
            if result_sum > 27:
                result = index - 1
                break
        final_result = final_result + result
        print(result)
    print(final_result)
    print(number_of_lines)
