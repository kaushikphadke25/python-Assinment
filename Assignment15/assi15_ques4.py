from functools import reduce

addition = lambda a, b: a + b

def main():
    data = [1, 2, 3, 4, 5, 6]
    print("Input data:", data)

    result = reduce(addition, data)

    print("Addition of all elements:", result)

if __name__ == "__main__":
    main()