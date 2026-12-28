
import numpy as np

arr = np.array([])

while True:
    print("\n=====welcome to numpy analyzer=====")
    print("1. Create Array")
    print("2. Math Operations")
    print("3. Combine and Split")
    print("4. Search, Sort and Filter")
    print("5. Statistics")
    print("6. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        r = int(input("Enter rows: "))
        c = int(input("Enter columns: "))

        a = list(map(int, input("Enter elements: ").split()))
        arr = np.array(a).reshape(r, c)

        print("Array:", arr)

        s = input("Do you want slicing? (y/n): ")
        if s == "y":
            r1 = int(input("Row start: "))
            r2 = int(input("Row end: "))
            c1 = int(input("Column start: "))
            c2 = int(input("Column end: "))

            print(arr[r1:r2, c1:c2])

    elif ch == 2:
        b = list(map(int, input("Enter second array: ").split()))
        b = np.array(b).reshape(arr.shape)

        print("1.Add 2.Subtract 3.Multiply 4.Divide")
        op = int(input("Enter operation: "))

        if op == 1:
            print(arr + b)
        elif op == 2:
            print(arr - b)
        elif op == 3:
            print(arr * b)
        elif op == 4:
            print(arr / b)

    elif ch == 3:
        print("1.Combine 2.Split")
        op = int(input("Enter choice: "))

        if op == 1:
            b = list(map(int, input("Enter elements: ").split()))
            b = np.array(b).reshape(arr.shape)
            arr = np.vstack((arr, b))
            print(arr)

        elif op == 2:
            p = int(input("Number of splits: "))
            print(np.vsplit(arr, p))

    elif ch == 4:
        print("1.Search 2.Sort 3.Filter")
        op = int(input("Enter choice: "))

        if op == 1:
            x = int(input("Enter value: "))
            print(np.where(arr == x))

        elif op == 2:
            print(np.sort(arr, axis=1))

        elif op == 3:
            x = int(input("Enter value: "))
            print(arr[arr > x])

    elif ch == 5:
        print("1.Sum 2.Mean 3.Median 4.Std 5.Variance")
        op = int(input("Enter choice: "))

        if op == 1:
            print(np.sum(arr))
        elif op == 2:
            print(np.mean(arr))
        elif op == 3:
            print(np.median(arr))
        elif op == 4:
            print(np.std(arr))
        elif op == 5:
            print(np.var(arr))

    elif ch == 6:
        print("Goodbye!")
        break

    else:
        print("Invalid choice")
