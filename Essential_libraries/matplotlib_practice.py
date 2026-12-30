#import library
import matplotlib.pyplot as plt

grade=['A','B','C','D','F']
rank=[1,2,3,4,5]

#bar chart
plt.bar(grade,rank)
plt.title("Bar chart")
plt.xlabel("Grade")
plt.ylabel("Rank")
plt.show()

#line chart
plt.plot(grade,rank)
plt.title("Line chart")
plt.xlabel("Grade")
plt.ylabel("Rank")
plt.show()

#  scatter chart
plt.scatter(grade,rank)
plt.title("Scatter chart")
plt.xlabel("Grade")
plt.ylabel("Rank")
plt.show()

#histogram
plt.hist(rank,bins=5)
plt.title("Histogram")
plt.xlabel("Rank")
plt.ylabel("Frequency")
plt.show()