# Hierarchical Inheritance in Python

This Python project demonstrates **Hierarchical Inheritance** using a base class `Details` and two derived classes `Employee` and `Patient`. The program collects and displays details for both employees and patients.

## 🎯 Aim

To write a Python program that uses **Hierarchical Inheritance** to input and display **Employee** and **Patient** details.

## 📘 Description

- **Base Class:** `Details`
  - Stores common attributes: `name`, `age`
  - Provides methods: `getName()`, `getAge()`

- **Derived Class 1:** `Employee`
  - Inherits from `Details`
  - Adds: `employee_id`, `department`
  - Method: `getEmployeeDetails()`

- **Derived Class 2:** `Patient`
  - Inherits from `Details`
  - Adds: `patient_id`, `disease`
  - Method: `getPatientDetails()`

## 🧠 Algorithm

1. Create base class `Details` with common attributes.
2. Create `Employee` class extending `Details`, adding employee-specific data.
3. Create `Patient` class extending `Details`, adding patient-specific data.
4. Get user input for employee and patient data.
5. Display collected information using class methods.

## Program

Program file: [`Question-3.py`](Question-3.py)

```python
class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age

class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department

    def getEmployeeDetails(self):
        print(f"Employee Name: {self.getName()}, Age: {self.getAge()}, ID: {self.employee_id}, Department: {self.department}")

class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print(f"Patient Name: {self.getName()}, Age: {self.getAge()}, ID: {self.patient_id}, Disease: {self.disease}")

print("--- Enter Employee Details ---")
e_name = input("Enter employee name: ")
e_age = int(input("Enter employee age: "))
e_id = input("Enter employee ID: ")
e_dept = input("Enter department: ")
emp = Employee(e_name, e_age, e_id, e_dept)

print("--- Enter Patient Details ---")
p_name = input("Enter patient name: ")
p_age = int(input("Enter patient age: "))
p_id = input("Enter patient ID: ")
p_disease = input("Enter disease: ")
pat = Patient(p_name, p_age, p_id, p_disease)

print("\n--- Collected Details ---")
emp.getEmployeeDetails()
pat.getPatientDetails()
```

## Sample Output

```text
--- Enter Employee Details ---
Enter employee name: Alice
Enter employee age: 28
Enter employee ID: E101
Enter department: CSE
--- Enter Patient Details ---
Enter patient name: Bob
Enter patient age: 35
Enter patient ID: P205
Enter disease: Fever

--- Collected Details ---
Employee Name: Alice, Age: 28, ID: E101, Department: CSE
Patient Name: Bob, Age: 35, ID: P205, Disease: Fever
```

![Question-3 Output](screenshots/Question-3.png)
