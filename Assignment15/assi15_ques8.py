from functools import reduce

product= lambda a, b: a * b

def main():
    data = [1, 2, 3, 4, 5, 6]
    print("Input data:", data)

    result = reduce(product, data)

    print("product of all elements:", result)

if __name__ == "__main__":
    main()