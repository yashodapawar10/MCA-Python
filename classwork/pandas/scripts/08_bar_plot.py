import numpy as np
import matplotlib.pyplot as plt

#Student Names
students=np.array(["Charu","Bharat","Swara","Ashish","Rohan"])

#marks
marks=np.array([
    [78,85,94,82],[89,35,96,79],[63,65,28,69],[55,46,65,77],[79,88,55,36]

])

subjects=["Python","DSA","ADBMS","NT"]

print(marks)
print(subjects)

#calculate subject wise average
sub_avg=marks.mean(axis=0)

#calculate student wise average
std_avg=marks.mean(axis=1)

print("Subject wise average: ", sub_avg)
print("Student wise average: ", std_avg )



#barchart -student wise average

plt.bar(
students,std_avg,color=["blue","green","orange","purple"]
)

plt.title("Student wise average")
plt.xlabel("Students")
plt.ylabel("Average marks")

plt.ylim(0,100)
plt.grid(axis="y")
plt.show()