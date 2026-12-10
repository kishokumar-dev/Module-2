# Functions in Python: Modulo Calculator

## 🎯 Aim
To write a Python program that defines a function which accepts two values and returns their **modulo** using the `%` operator.

## 🧠 Algorithm
1. Define a function called `result` that takes two arguments `a` and `b`.
2. Inside the function, compute the modulo using `a % b`.
3. Print the result of the modulo operation.
4. Get two integer inputs from the user.
5. Call the `result` function with the user-provided values.

## 🧾 Program

File: [Question-2.py](Question-2.py)

```python
def result(a, b):
    print("Modulo:", a % b)


num1 = int(input("Enter first integer: "))
num2 = int(input("Enter second integer: "))
result(num1, num2)
```

## Output

```text
Enter first integer: 17
Enter second integer: 5
Modulo: 2
```

![Output Screenshot](screenshots/Question-2.png)

## Result
Thus, the Python program to compute the modulo of two numbers using a function was executed and verified successfully.
