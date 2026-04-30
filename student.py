import matplotlib.pyplot as plt
import numpy as np
students = ["ARUN","BINA","CHETAN","DIVYA","ESHA"]
marks = [75,85,90,70,95]
plt.scatter(students,marks)
plt.xlabel("student name")
plt.ylabel("marks")
plt.title("student marks")
plt.grid()
plt.show()
