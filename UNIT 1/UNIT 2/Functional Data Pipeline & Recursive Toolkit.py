# Name : Kishlay Raj, ERP : RU-25-10688, UNIT : 2, Q : 2.2

total_operations = 0

# Recursive Functions
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)


def list_sum(arr):
    if len(arr) == 0:
        return 0
    return arr[0] + list_sum(arr[1:])


def binary_search(arr, low, high, key):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, low, mid-1, key)
    else:
        return binary_search(arr, mid+1, high, key)


# Default Arguments
def student(name, course="Python"):
    print(name, course)


# Keyword Arguments
def employee(name, age):
    print("Name:", name, "Age:", age)


# Local and Global Scope
def show_scope():
    local = 10
    print("Local:", local)
    print("Global:", total_operations)


while True:
    print("\n1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default Arguments")
    print("6. Keyword Arguments")
    print("7. Local/Global Scope")
    print("8. Data Transformation")
    print("9. Exit")

    try:
        ch = int(input("Enter choice: "))
    except ValueError:
        print("Invalid input!")
        continue

    if ch == 9:
        break

    if ch == 1:
        n = int(input("Enter terms: "))
        for i in range(n):
            print(fibonacci(i), end=" ")
        total_operations += 1

    elif ch == 2:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))
        total_operations += 1

    elif ch == 3:
        arr = list(map(int, input("Enter list: ").split()))
        print("Sum:", list_sum(arr))
        total_operations += 1

    elif ch == 4:
        arr = sorted(list(map(int, input("Enter numbers: ").split())))
        key = int(input("Enter search value: "))
        print("Index:", binary_search(arr, 0, len(arr)-1, key))
        total_operations += 1

    elif ch == 5:
        student("Kishlay")
        student("Kishlay", "Data Science")
        total_operations += 1

    elif ch == 6:
        employee(age=20, name="Kishlay")
        total_operations += 1

    elif ch == 7:
        show_scope()
        total_operations += 1

    elif ch == 8:
        arr = list(map(int, input("Enter numbers: ").split()))

        clean = list(filter(lambda x: x >= 0, arr))
        even = list(filter(lambda x: x % 2 == 0, clean))
        discount = list(map(lambda x: x * 0.9, even))
        square = list(map(lambda x: x**2, even))

        print("Clean:", clean)
        print("Even:", even)
        print("Discounted:", discount)
        print("Squared:", square)
        total_operations += 1

    else:
        print("Invalid choice!")
        continue

    print("Total Operations:", total_operations)

print("Program Exited!")
