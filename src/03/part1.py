raw_input = open('input.txt').read()
# TODO: CHANGE TO 141
LENGTH = 141

lines = raw_input.split('\n')
# print(lines)

line_pos = 0
cur_line_pos = 0

# Lines
count = 0
while line_pos < LENGTH:
    cur_line = lines[line_pos]

    # Columns
    while cur_line_pos < LENGTH:
        # Skip if not tree (#)
        if cur_line[cur_line_pos] == '.':
            cur_line_pos += 1
            continue

        temp_line_pos = cur_line_pos + 1
        # Looking ahead on the row should never be out of index
        while temp_line_pos < LENGTH:
            # print(temp_line_pos)
            if cur_line[temp_line_pos] == '.':
                temp_line_pos += 1
                continue
            # check if difference between temp and current
            length_diff = temp_line_pos - cur_line_pos
            # Check if valid amount down and
            if length_diff + line_pos < LENGTH:
                # print(f'cur_line_pos: {cur_line_pos} temp_line_pos: {temp_line_pos} length diff: {length_diff}')
                # In future down
                if lines[line_pos+length_diff][temp_line_pos] == '#' and lines[line_pos+length_diff][cur_line_pos] == '#':
                    count += 1

            temp_line_pos += 1

        cur_line_pos += 1


    cur_line_pos = 0

    line_pos += 1

print(count)