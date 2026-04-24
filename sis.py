import matplotlib.pyplot as plt
import random

# pyplot is a collection of contain that make matplotlib work like MATLAB.

# Create the simple chart

# Data 



#===============LINE CHART================

x= [1,2,3,4,5]
y=[10,20,25, 35, 45]

# plt.plot(x,y) # LINE CHART
# plt.show()


# =========================================  Customize Chart ==========================================
# plt.figure(figsize=(4,3))# it will give the figure size of the chart
# plt.plot(x,y, color = "gold" , marker = "o" ,linestyle ="dashed" , linewidth =2, markersize =12)
# plt.title("The Titile is : Dhurandhar Sale 2026")
# plt.xlabel("x- Axis label is here")
# plt.ylabel("y- Axis label is here")
# plt.show()



# #==============Advance line chrt - multiple lines & legends===========
# x=[1,2,3,4,5]
# y1=[10,20,25,35,45]
# y2=[20,30,35,45, 55]

# plt.plot(x, y1, label = 'Sales 2024')
# plt.plot(x, y2, label = 'Sales 2025')
# plt.title("Dhurandhar Salrs Comparision 2024 & 2025")

# plt.xlabel("Months")
# plt.ylabel("Sales")


# plt.legend()
# plt.show()





# subjects = ['Maths', 'Science', 'English', 'History', 'Computer']


# student1 = [85, 78, 88, 72, 90]
# student2 = [80, 82, 84, 75, 95]


# plt.plot(subjects, student1, marker='o', label='Student 1')
# plt.plot(subjects, student2, marker='s', label='Student 2')

# plt.title("Comparison of Marks of Two Students")
# plt.xlabel("Subjects")
# plt.ylabel("Marks")


# plt.legend()
# plt.show()


#===========Bar chart=============

# x= [1,2,3,4,5]
# y=[10,20,25, 35, 45]
# plt.bar(x,y)
# plt.title("Bar Chart ")
# plt.show()

import matplotlib.pyplot as plt
import numpy as np

subjects = ['Maths', 'Science', 'English', 'History', 'Computer']

# 3-4 students ka example (10 bhi same pattern se add kar sakte ho)
s1 = [85, 78, 88, 72, 90]
s2 = [80, 82, 84, 75, 95]
s3 = [70, 75, 80, 65, 85]

x = np.arange(len(subjects))
w = 0.2

plt.bar(x, s1, width=w, label='Student 1')
plt.bar(x+w, s2, width=w, label='Student 2')
plt.bar(x+2*w, s3, width=w, label='Student 3')

plt.xticks(x+w, subjects)
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("Students Marks Comparison")

plt.legend()
plt.show()


# #===================================Histogram=======
# data = [ random.randint(1,100) for i in range (100)]
# plt.hist(data, bins =5)
# plt.title("Histogram Example")
# plt.show()


#=====pie=====
# categories = ["A", "B", "C", "D", "E"]
# sales= [10, 20, 55, 35, 45]


# plt.pie(sales, labels = categories,autopct ='%1.1f%%')
# plt.title("pie chart example")
# plt.show()











