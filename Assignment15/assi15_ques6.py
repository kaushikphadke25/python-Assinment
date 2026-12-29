from functools import reduce

minimum= lambda a, b: min (a,b)

def main():
    data = [1, 2, 3, 4, 5, 6]
    print("Input data:", data)

    result = reduce(minimum, data)

    print("minimum of all elements:", result)

if __name__ == "__main__":
    main()