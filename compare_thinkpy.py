#Chapter 6 compare function

def compare(x, y):
    if x > y:
        return 1
    elif x == y:
        return 0
    elif x < y:
        return -1
    else:
        print("What is going on here?")

x = int(input("What is x?"))
y = int(input("What is y?"))

ans = compare(x, y)

#You can run a print statement in the interpreter on the variable ans to see the return value for compare
