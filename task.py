# functions
def avg ():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number: "))
    average = (a + b + c) / 3
    print("The average of three numbers is:", average)
avg()

def goodday(name, ending):
    print("Have a good day!" + name)
    print(ending)
    return "Goodbye!"
z = goodday(" Areeb", " See you later!")
print(z)

# Recursion
def factorial(n):
    if n == 1 or n == 0:
        return 1
    else:
        return n * factorial(n - 1)
input_number = int(input("Enter a number to find its factorial: "))
print("The factorial of", input_number, "is", factorial(input_number))

# Practice Problems
# Question 1

def greatest(a , b , c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
print("The greatest number is:", greatest(num1, num2, num3))

# Question 2
def F_to_C(fahrenheit):
    celsius = (fahrenheit - 32) * 5.0/9.0
    return celsius
temp_f = float(input("Enter temperature in Fahrenheit: "))
print("Temperature in Celsius:", F_to_C(temp_f))

# Question 3
i = 1
o = 5
print(i , end="")
print(o , end="")

# Question 4
def sum (n):
    if n == 1:
        return 1
    else:
        return sum(n-1) + n
num = int(input("Enter a number: "))
print("The sum of first", num, "natural numbers is:", sum(num))

# Question 5
def star(n):
    if n > 0:
        print("*" * n)
        star(n - 1)
    else:
        print("")
num_stars = int(input("Enter the number of rows for the star pattern: "))
star(num_stars)

# Question 6
def inches_to_cm(inches):
    cm = inches * 2.54
    return cm
length_in_inches = float(input("Enter length in inches: "))
print("Length in centimeters:", inches_to_cm(length_in_inches))

# Question 7
def rem (l, word):
    n=[]
    for item in l:
        if not item == word:
            n.append(item.strip(word))
    return n
lst = ['apple', 'banana', 'apple', 'cherry', 'date', 'apple']
print(rem(lst, 'a'))

# Question 8
def table(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")
num_table = int(input("Enter a number to print its multiplication table: "))
table(num_table)