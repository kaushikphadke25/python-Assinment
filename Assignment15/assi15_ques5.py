from functools import reduce

maximum = lambda a, b: max(a,b)

def main():
    data = [1, 2, 3, 4, 5, 6]
    print("Input data:", data)

    result = reduce(maximum, data)

    print("maximum of all elements:", result)

if __name__ == "__main__":
    main()