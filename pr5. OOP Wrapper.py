class Employee:
    def __init__(self, employee_id=0, name="Unknown", age=0, salary=0.0):
        self.__employee_id = employee_id
        self.name = name
        self.age = age
        self.__salary = salary

    def display_info(self):
        print("employee_id:", self.__employee_id)
        print("Name:", self.name)
        print("age:", self.age)
        print("salary:", self.__salary)    

    

class Manager(Employee):
    def __init__(self, employee_id=0, name="Unknown", age=0, salary=0.0, department="General"):
        super().__init__(employee_id, name, age, salary)
        self.department = department

    def display(self):
        super().display()
        print(f"  Role: Manager | Department: {self.department}")


class Developer(Employee):
    def __init__(self, employee_id=0, name="Unknown", age=0, salary=0.0, programming_language="Python"):
        super().__init__(employee_id, name, age, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print(f"  Role: Developer | Language: {self.programming_language}")


def main():
    employees = []

    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. Add Manager")
        print("3. Add Developer")
        print("4. Display All Employees")
        print("5. Update Salary")
        print("6. Check Subclasses (issubclass)")
        print("7. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            emp_id = int(input("ID: "))
            name = input("Name: ")
            age = int(input("Age: "))
            salary = float(input("Salary: "))
            employees.append(Employee(emp_id, name, age, salary))

        elif choice == "2":
            emp_id = int(input("ID: "))
            name = input("Name: ")
            age = int(input("Age: "))
            salary = float(input("Salary: "))
            dept = input("Department: ")
            employees.append(Manager(emp_id, name, age, salary, dept))

        elif choice == "3":
            emp_id = int(input("ID: "))
            name = input("Name: ")
            age = int(input("Age: "))
            salary = float(input("Salary: "))
            lang = input("Programming Language: ")
            employees.append(Developer(emp_id, name, age, salary, lang))

        elif choice == "4":
            if not employees:
                print("No employees found.")
            for emp in employees:
                emp.display()

        elif choice == "5":
            emp_id = int(input("Enter Employee ID: "))
            new_salary = float(input("Enter New Salary: "))
            for emp in employees:
                if emp.get_employee_id() == emp_id:
                    emp.set_salary(new_salary)
                    print("Salary updated.")
                    break
            else:
                print("Employee not found.")

        elif choice == "6":
            print("Manager is subclass of Employee:", issubclass(Manager, Employee))
            print("Developer is subclass of Employee:", issubclass(Developer, Employee))

        elif choice == "7":
            print("Exit")    


if __name__ == "__main__":
    main()
       