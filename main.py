def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# مثال استفاده از تابع:
number = int(input("لطفا یک عدد وارد کنید: "))
print("فاکتوریل", number, "برابر است با:", factorial(number))

for i in range(10):
    print(i)