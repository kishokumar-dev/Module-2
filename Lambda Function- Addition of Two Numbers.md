# Lambda Function in Python: Addition of Two Numbers

## 🎯 Aim
To write a Python program that defines a **lambda function** which takes two arguments `a` and `b`, and returns their sum.

## 🧠 Algorithm
1. Get two integer inputs from the user.
2. Use a **lambda function** to define a function `f` that returns `a + b`.
3. Call the function with the user inputs and print the result.

## 🧾 Program

File: [Question-3.py](Question-3.py)

```python
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
f = lambda a, b: a + b
print("Sum:", f(num1, num2))
```

## Output

```text
Enter first number: 15
Enter second number: 25
Sum: 40
```

![Output Screenshot](screenshots/Question-3.png)

## Result
Thus, the Python program to add two numbers using a lambda function was executed and verified successfully.
