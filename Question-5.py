class Calculation1:
    def Summation(self, a, b):
        return a + b


class Calculation2:
    def Subtraction(self, a, b):
        return a - b


class Derived(Calculation1, Calculation2):
    def Division(self, a, b):
        if b == 0:
            return "Undefined (division by zero)"
        return a / b


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

calc = Derived()
print("Addition:", calc.Summation(num1, num2))
print("Subtraction:", calc.Subtraction(num1, num2))
print("Division:", calc.Division(num1, num2))
