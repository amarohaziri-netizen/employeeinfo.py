class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department


manager = Manager("Ammar", 5000, "HR")
print("Name: " + manager.name)
print("Salary: " + str(manager.salary))
print("Department: " + manager.department)

