try:
    square = lambda x: x ** 2

    numbers = range(1, 21)

    squares = list(map(square, numbers))

    print("Squares:", squares)

    even_squares = [num for num in squares if num % 2 == 0]
    print("Even Squares:", even_squares)

except Exception as e:
    print("An error occurred:", e)