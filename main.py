while True:
    print("--------calculaor-----------")
    print("1. add")
    print("2. subt")
    print("3. div (a/b)")
    print("4. multi")
    print("5. power ( a^b )")
    print("6. root -> a is number , b is how much root")
    print("7. exit")
    c = (input("choice : "))
    if c == "7":
        print("exiting......")
        break
    a = int(input("a : "))
    b = int(input("b : "))
    if c == "1":
        val = a + b
    elif c == "2":
        val = a-b
    elif c == "3":
        if b != 0:
            val = a/b
        else:
            print ("b should not be equal to 0")
    elif c == "4":
        val = a*b
    elif c == "5":
        val = a**b
    elif c == "6":
        if b != 0:
            b = 1/b
            val = a**b
        else:
            print("invalid")
    else:
        print("invalid choice")
    print("your ans : " , val)
    print("😎")