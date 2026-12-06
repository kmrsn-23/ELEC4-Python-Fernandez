
# Base case: 0 and 1 return 1.
# Recursive call: n multiplied by factorial of n - 1.
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: 0 returns 0 and 1 returns 1.
# Recursive call: add the two previous Fibonacci numbers.
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: 0 returns 0.
# Recursive call: add n to the sum of n - 1.
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: an empty list returns False.
# Recursive call: search the remaining list.
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def main():
    while True:
        print("\n==============================")
        print("       RECURSION TOOLKIT")
        print("==============================")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")

        choice = input("\nChoose a function: ")

        try:
            if choice == "1":
                n = int(input("Enter a non-negative number: "))
                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Factorial:", factorial(n))

            elif choice == "2":
                n = int(input("Enter the number of Fibonacci terms: "))
                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    terms = [fibonacci(i) for i in range(n)]
                    print("Fibonacci terms:", terms)

            elif choice == "3":
                n = int(input("Enter a non-negative number: "))
                if n < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Sum:", sum_numbers(n))

            elif choice == "4":
                items = input("Enter numbers separated by spaces: ").split()
                items = [int(item) for item in items]
                target = int(input("Enter number to search: "))

                if search(items, target):
                    print("Target found!")
                else:
                    print("Target not found.")

            elif choice == "5":
                print("Exiting program...")
                break

            else:
                print("Invalid choice. Please select 1-5.")

        except ValueError:
            print("Invalid input. Please enter valid numbers.")


if __name__ == "__main__":
    main()
