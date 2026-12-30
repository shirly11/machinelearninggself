#import libraries
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "grade": ['A', 'B', 'C', 'D', 'F'],
    "rank": [1, 2, 3, 4, 5],
    "Name": ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],

}

df = pd.DataFrame(data)
#bar chart
sns.barplot(data=df, x="grade", y="rank")
plt.title("Student Performance")
plt.show()

#heatmap
sns.heatmap(
    df[[ "grade","rank"]].corr(),
    annot=True,
    cmap="coolwarm"
)


plt.show()
