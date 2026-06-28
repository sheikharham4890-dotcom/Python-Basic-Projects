import random
import math

try:
    numbers = set()

    print("Enter 10 numbers:")
    for i in range(10):
        num = int(input(f"Enter number {i + 1}: "))
        numbers.add(num)

    print("\nUnique numbers (Set):", numbers)

    num_tuple = tuple(numbers)
    print("Tuple:", num_tuple)

    if len(num_tuple) >= 3:
        random_nums = random.sample(num_tuple, 3)
        print("3 Random Numbers:", random_nums)
    else:
        print("Not enough unique numbers to select 3 random numbers.")

    total = sum(num_tuple)
    sqrt_value = math.sqrt(total)
    print("Square root of the sum:", sqrt_value)

except ValueError:
    print("Error: Please enter valid numbers.")

except TypeError:
    print("Error: Invalid data type.")

except Exception as e:
    print("An error occurred:", e)