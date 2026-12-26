# Question 11: Copy Selected Lines
with open("sample.txt", "r") as source_file:
    with open("even_line.txt", "w") as target_file:
        for line_num, line in enumerate(source_file, start=1):  # enumerate to track line number
            if line_num % 2 == 0:  # check if line is at even position
                target_file.write(line)