#STUDENT ANALYSIS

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

plt.plot(
subjects,sub_avg,color="green",marker="o",linestyle="-",linewidth=2,markersize=8
)
plt.title("Subject wise average")
plt.xlabel("Subjects")
plt.ylabel("Average marks")

plt.ylim(0,100)
plt.grid(True)
plt.show()

