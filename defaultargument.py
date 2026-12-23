def Square(no):
    result = 0
    result = no * no
    return result

def main():
    value = int(input("Enter number : "))

    ans = Square(value)
    print(ans)

if __name__ == "__main__":
    main()
