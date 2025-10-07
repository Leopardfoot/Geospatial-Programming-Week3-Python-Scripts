#Exercise 5.2
#fermat's last theorem: a**n + b**n == c**n a,b,and c negative for n > 2

def check_fermat(a, b, c, n):
    if n > 2 and a**n + b**n == c**n:
        print("Holy smokes, Fermat was wrong!")
    else:
        print("No, that doesn't work.")

def init_fermat():
    a = input("What is a in fermat's last theorem?")
    a = int(a)
    b = input("What is b in fermat's last theorem?")
    b = int(b)
    c = input("What is c in fermat's last theorem?")
    c = int(c)
    n = input("What is the exponent in fermat's last theorem?")
    n = int(n)
    check_fermat(a, b, c, n)

init_fermat()
