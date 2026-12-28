
import datetime   
import time
import math
import random
import string
import uuid


while True:
    print("\n===== MULTI UTILITY TOOLKIT =====")
    print("1. Date and Time")
    print("2. Mathematical Operations")
    print("3. Random Data Generation")
    print("4. Generate UUID")
    print("5. File Operations")
    print("6. Explore Modules")
    print("7. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        print("1. Current Date and Time")
        print("2. Date Difference")
        print("3. Custom Date Format")
        print("4. Stopwatch")
        

        op = int(input("Enter choice: "))

        if op == 1:

            print(datetime.datetime.now())

        elif op == 2:
            a = input("First date (YYYY-MM-DD): ")
            b = input("Second date (YYYY-MM-DD): ")
            d1 = datetime.datetime.strptime(a, "%Y-%m-%d")
            d2 = datetime.datetime.strptime(b, "%Y-%m-%d")
            print("Difference:", abs((d2 - d1).days), "days")
            
        elif op == 3:
             a = input("Date (YYYY-MM-DD): ")
             f = input("Format (example %d %B %Y): ")
             d = datetime.datetime.strptime(a, "%Y-%m-%d")
             print("Result:", d.strftime(f))

        elif op == 4:
             input("Press Enter to start")
             s = time.time()
             input("Press Enter to stop")
             e = time.time()
             print("Time:", round(e - s, 2), "seconds")
        

    elif ch == 2:
        print("1. Factorial")
        print("2. Compound Interest")
        print("3. Trigonometry")
        print("4. Area of Rectangle")

        op = int(input("Enter choice: "))

        if op == 1:
            n = int(input("Enter number: "))
            print("Factorial:", math.factorial(n))

        elif op == 2:
            p = float(input("Principal: "))
            r = float(input("Rate: "))
            t = float(input("Time: "))
            ans = p * (1 + r / 100) ** t
            print("Compound Interest:", round(ans - p, 2))

        elif op == 3:
            deg = float(input("Angle in degrees: "))
            rad = math.radians(deg)
            print("sin:", round(math.sin(rad), 4))
            print("cos:", round(math.cos(rad), 4))
            print("tan:", round(math.tan(rad), 4))

        elif op == 4:
            s = input("1.Circle 2.Rectangle 3.Triangle: ")
            if s == "1":
                r = float(input("Radius: "))
                print("Area:", round(math.pi * r * r, 2))
            elif s == "2":
                l = float(input("Length: "))
                w = float(input("Width: "))
                print("Area:", l * w)
            elif s == "3":
                b = float(input("Base: "))
                h = float(input("Height: "))
                print("Area:", 0.5 * b * h)
    elif ch == 3:
        print("1. Random Number")
        print("2. Random List")
        print("3. Random Password")
        print("4. Random OTP")
        
        op = int(input("Enter choice: "))

        if op == 1:
            print(random.randint(1, 100))

        elif op == 2:
            n = int(input("How many numbers: "))
            mylist = []
            for i in range(n):
                mylist.append(random.randint(1, 100))
            print("List:", mylist)

        elif op == 3:
            password = ''.join(random.choices(
                string.ascii_letters + string.digits, k=8))
            print("Password:", password)

        elif op == 4:
            otp = ""
            for i in range(6):
                otp = otp + str(random.randint(0, 9))
            print("OTP:", otp)
        

    elif ch == 4:
        print("Generated UUID:", uuid.uuid4())

    elif ch == 5:
        print("1. Create File")
        print("2. Write File")
        print("3. Read File")
        print("4. Append File")

        op = int(input("Enter choice: "))
        #name = input("Enter file name: ")

        if op == 1:
            name = input("File name: ")
            f = open(name, "w")
            f.close()
            print("File created!")

        elif op == 2:
            name = input("File name: ")
            text = input("Enter data: ")
            f = open(name, "w")
            f.write(text)
            f.close()
            print("Data written!")

        elif op == 3:
            name = input("File name: ")
            f = open(name, "r")
            print("Content:", f.read())
            f.close()

        elif op == 4:
            name = input("File name: ")
            text = input("Enter data: ")
            f = open(name, "a")
            f.write("\n" + text)
            f.close()
            print("Data added!")
    
        elif ch == 6:
            print("1. math")
            print("2. random")
            print("3. datetime")
            print("4. mytools")

        name = input("Enter module name: ")

        if name == "math":
            print(dir(math))
        elif name == "random":
            print(dir(random))
        elif name == "datetime":
            print(dir(datetime))
        elif name == "mytools":
            print(dir(mytools))
        else:
            print("Module not found!")

    elif ch == 7:
        print("Thank you for!")
        break

    else:
        print("Invalid choice!")
