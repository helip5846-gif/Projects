
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("D:\python\sales.csv")


class SalesDataAnalyzer:

    def __init__(self):
        self.data = df

    # Show data
    def explore_data(self):
        print(self.data)
        print(self.data.info())
        print(self.data.describe())

    # Clean data
    def clean_data(self):
        self.data = self.data.drop_duplicates()
        self.data = self.data.fillna(0)
        print("Data cleaned")
        print(self.data)

    # Mathematical operations
    def mathematical_operations(self):
        a = np.array(self.data.select_dtypes(include=np.number).iloc[:, 0])

        print("Array:", a)
        print("First value:", a[0])
        print("First three values:", a[0:3])
        print("Addition:", a + 100)
        print("Total:", np.sum(a))
        print("Average:", np.mean(a))

    # Combine data
    def combine_data(self):
        new_data = self.data
        result = pd.concat([self.data, new_data])
        print(result)

    # Split data
    def split_data(self):
        first = self.data.iloc[:len(self.data)//2]
        second = self.data.iloc[len(self.data)//2:]

        print("First Part:")
        print(first)

        print("Second Part:")
        print(second)

    # Search, sort and filter
    def search_sort_filter(self):
        col = self.data.select_dtypes(include=np.number).columns[0]

        print("Search:")
        print(self.data[self.data[col] == self.data[col].iloc[0]])

        print("Sort:")
        print(self.data.sort_values(col))

        print("Filter:")
        print(self.data[self.data[col] > self.data[col].mean()])

    # Aggregate functions
    def aggregate_functions(self):
        col = self.data.select_dtypes(include=np.number).columns[0]

        print("Total:", self.data[col].sum())
        print("Average:", self.data[col].mean())
        print("Maximum:", self.data[col].max())
        print("Minimum:", self.data[col].min())

    # Statistical analysis
    def statistical_analysis(self):
        print(self.data.describe())

        col = self.data.select_dtypes(include=np.number).columns[0]

        print("Standard Deviation:", self.data[col].std())
        print("Variance:", self.data[col].var())
        print("Median:", self.data[col].median())

    # Pivot table
    def create_pivot_table(self):
        col = self.data.select_dtypes(include=np.number).columns[0]

        table = pd.pivot_table(
            self.data,
            values=col,
            aggfunc="sum"
        )

        print(table)

    # Graphs
    def visualize_data(self):

        col = self.data.select_dtypes(include=np.number).columns[0]

        plt.bar(range(len(self.data)), self.data[col])
        plt.title("Bar Chart")
        plt.show()

        plt.plot(self.data[col])
        plt.title("Line Chart")
        plt.show()

        plt.scatter(range(len(self.data)), self.data[col])
        plt.title("Scatter Plot")
        plt.show()

        plt.pie(self.data[col].head(5), labels=self.data.index[:5])
        plt.title("Pie Chart")
        plt.show()

        plt.hist(self.data[col])
        plt.title("Histogram")
        plt.show()

        plt.stackplot(range(len(self.data)), self.data[col])
        plt.title("Stack Plot")
        plt.show()

        sns.boxplot(y=self.data[col])
        plt.title("Box Plot")
        plt.show()

        numeric_data = self.data.select_dtypes(include=np.number)

        sns.heatmap(numeric_data.corr(), annot=True)
        plt.title("Heatmap")
        plt.show()


obj = SalesDataAnalyzer()

while True:

    print("\n1. Explore Data")
    print("2. Clean Data")
    print("3. Mathematical Operations")
    print("4. Combine Data")
    print("5. Split Data")
    print("6. Search, Sort and Filter")
    print("7. Aggregate Functions")
    print("8. Statistical Analysis")
    print("9. Pivot Table")
    print("10. Show Graphs")
    print("11. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        obj.explore_data()

    elif choice == "2":
        obj.clean_data()

    elif choice == "3":
        obj.mathematical_operations()

    elif choice == "4":
        obj.combine_data()

    elif choice == "5":
        obj.split_data()

    elif choice == "6":
        obj.search_sort_filter()

    elif choice == "7":
        obj.aggregate_functions()

    elif choice == "8":
        obj.statistical_analysis()

    elif choice == "9":
        obj.create_pivot_table()

    elif choice == "10":
        obj.visualize_data()

    elif choice == "11":
        print("Thank you!")
        break

    else:
        print("Wrong choice")
