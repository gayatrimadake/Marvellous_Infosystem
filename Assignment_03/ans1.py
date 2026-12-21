def multiplication (no1,no2):
    result = 0
    result = no1 * no2
    return result

def main():
    value1 = int(input("enter first number:"))
    value2 = int(input("enter second number:"))

    result = multiplication(value1,value2)
    print("multiplication is:", result)

main()
