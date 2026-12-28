
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"D:\python\titanic.csv")

while True:

    print("\nTITANIC SURVIVAL ANALYSIS")
    print("1. Show Dataset")
    print("2. Survival Analysis")
    print("3. Age Analysis")
    print("4. Class Analysis")
    print("5. Gender Analysis")
    print("6. Show Graphs")
    print("7. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        print(df.head())
        print("Total Passengers:", len(df))

    elif ch == "2":
        print("Not Survived:", (df["Survived"] == 0).sum())
        print("Survived:", (df["Survived"] == 1).sum())

        rate = df["Survived"].mean() * 100
        print("Survival Rate:", round(rate, 2), "%")

    elif ch == "3":
        print("Average Age:", round(df["Age"].mean(), 2))
        
        sns.histplot(df["Age"].dropna())
        plt.title("Age Analysis")
        plt.show()
        
        

    elif ch == "4":
        pclass = df.groupby("Pclass")["Survived"].mean() * 100
        print(pclass)

        pclass.plot(kind="bar")
        plt.title("Survival by Class")
        plt.show()

    elif ch == "5":
        gender = df.groupby("Sex")["Survived"].mean() * 100
        print(gender)
        
        gender.plot(kind="bar")
        plt.title("Survival by Gender")
        plt.show()
        

    elif ch == "6":
        sns.countplot(data=df, x="Survived")
        plt.title("Survival Count")
        plt.show()

    elif ch == "7":
        print("Thank You!")
        break

    else:
        print("\nInvalid Choice!")
