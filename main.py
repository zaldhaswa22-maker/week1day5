<<<<<<< HEAD

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# 1. Create sample student dataset
data = {
    "Student": ["A", "B", "C", "D", "E"],
    "Maths": [80, 70, 90, 60, 85],
    "Science": [75, 85, 95, 65, 80],
    "English": [70, 80, 85, 75, 90]
}

df = pd.DataFrame(data)

# 2. Display dataset
print("Student Dataset:")
print(df)

print("\nDataset Information:")
print(df.describe())

# 3. Calculate average marks using NumPy
df["Average"] = np.mean(df[["Maths", "Science", "English"]], axis=1)

print("\nAverage Marks:")
print(df[["Student", "Average"]])

# 4. Bar chart
plt.figure()
plt.bar(df["Student"], df["Average"])
plt.title("Average Marks of Students")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.savefig("bar_chart.png")
plt.show()

# 5. Line graph
plt.figure()
plt.plot(df["Student"], df["Average"], marker="o")
plt.title("Student Performance")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.savefig("line_graph.png")
plt.show()

# 6. Histogram
plt.figure()
plt.hist(df["Average"], bins=5)
plt.title("Distribution of Marks")
plt.xlabel("Average Marks")
plt.ylabel("Frequency")
plt.savefig("histogram.png")
plt.show()

# 7. Scatter plot
plt.figure()
plt.scatter(df["Maths"], df["Science"])
plt.title("Maths vs Science Marks")
plt.xlabel("Maths")
plt.ylabel("Science")
plt.savefig("scatter_plot.png")
plt.show()

# 8. Seaborn heatmap
plt.figure()
sns.heatmap(df[["Maths", "Science", "English"]].corr(),
            annot=True, cmap="coolwarm")
plt.title("Subject Correlation")
plt.savefig("heatmap.png")
plt.show()

print("\nAll visualisations completed successfully!")
=======

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# 1. Create sample student dataset
data = {
    "Student": ["A", "B", "C", "D", "E"],
    "Maths": [80, 70, 90, 60, 85],
    "Science": [75, 85, 95, 65, 80],
    "English": [70, 80, 85, 75, 90]
}

df = pd.DataFrame(data)

# 2. Display dataset
print("Student Dataset:")
print(df)

print("\nDataset Information:")
print(df.describe())

# 3. Calculate average marks using NumPy
df["Average"] = np.mean(df[["Maths", "Science", "English"]], axis=1)

print("\nAverage Marks:")
print(df[["Student", "Average"]])

# 4. Bar chart
plt.figure()
plt.bar(df["Student"], df["Average"])
plt.title("Average Marks of Students")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.savefig("bar_chart.png")
plt.show()

# 5. Line graph
plt.figure()
plt.plot(df["Student"], df["Average"], marker="o")
plt.title("Student Performance")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.savefig("line_graph.png")
plt.show()

# 6. Histogram
plt.figure()
plt.hist(df["Average"], bins=5)
plt.title("Distribution of Marks")
plt.xlabel("Average Marks")
plt.ylabel("Frequency")
plt.savefig("histogram.png")
plt.show()

# 7. Scatter plot
plt.figure()
plt.scatter(df["Maths"], df["Science"])
plt.title("Maths vs Science Marks")
plt.xlabel("Maths")
plt.ylabel("Science")
plt.savefig("scatter_plot.png")
plt.show()

# 8. Seaborn heatmap
plt.figure()
sns.heatmap(df[["Maths", "Science", "English"]].corr(),
            annot=True, cmap="coolwarm")
plt.title("Subject Correlation")
plt.savefig("heatmap.png")
plt.show()

print("\nAll visualisations completed successfully!")
>>>>>>> 5a947779ec71d244ebeb6784fb84c1ab0fb21d69
