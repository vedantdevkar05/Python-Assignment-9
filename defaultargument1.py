def Cube(no):
    result = 0
    result = no * no * no
    return result

def main():
    value = int(input("Enter number : "))

    ans = Cube(value)
    print(ans)

if __name__ == "__main__":
    main()
