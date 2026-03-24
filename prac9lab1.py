class Employee:
    def __init__(self):
        self.name = ""
        self.age = 0
        self.salary = 0

    def get_data(self):
        self.name = input("Enter name: ")
        self.age = int(input("Enter age: "))
        self.salary = float(input("Enter salary: "))

    def display_data(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Salary:", self.salary)


class Manager(Employee):   # Inheriting Employee
    def __init__(self):
        super().__init__()
        self.department = ""

    def get_manager_data(self):
        self.get_data()
        self.department = input("Enter department: ")

    def display_manager_data(self):
        self.display_data()
        print("Department:", self.department)


# Process 10 managers
managers = []

for i in range(10):
    print(f"\nEnter details of Manager {i+1}")
    m = Manager()
    m.get_manager_data()
    managers.append(m)

print("\n--- Manager Details ---")
for m in managers:
    m.display_manager_data()