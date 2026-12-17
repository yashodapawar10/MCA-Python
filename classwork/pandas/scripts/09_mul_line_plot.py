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


plt.plot(subjects,marks[0],marker="o",label="Charu")
plt.plot(subjects,marks[1],marker="s",label="Bharat")
plt.plot(subjects,marks[2],marker="^",label="Swara")
plt.plot(subjects,marks[3],marker="d",label="Ashish")
plt.plot(subjects,marks[4],marker="*",label="Rohan")

plt.title("Subject wise Student performance")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.legend()
plt.ylim(0,100)
plt.grid(True)
plt.show()