print("===== Even/Odd & Prime Number Checker =====")

num = int(input("Enter a number: "))

# Even or Odd Check
if num % 2 == 0:
    print(num, "is Even")

else:
    print(num, "is Odd")

# Prime Number Check
if num > 1:

    is_prime = True

    for i in range(2, int(num ** 0.5) + 1):

        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(num, "is a Prime Number")

    else:
        print(num, "is NOT a Prime Number")

else:
    print(num, "is NOT a Prime Number")
