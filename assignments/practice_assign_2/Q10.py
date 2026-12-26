# Question 10: File Comparison
with open("sample.txt", "r") as f1:  # open file1 in read mode
    content1 = f1.read()
with open("myfile.txt", "r") as f2:  # open file2 in read mode
    content2 = f2.read()

if content1 == content2:  # compare contents
    print("The files are identical")
else:
    print("The files are different")