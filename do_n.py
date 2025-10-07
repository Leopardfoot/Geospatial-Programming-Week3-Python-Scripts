# 5.9 do_n

'''def do_n(f, n):
    for i in range(n):
        f

do_n(print("hi"), 5)'''

def do_n(f, p, n):
    if n <= 0:
        return
    else:
        f(p)
        do_n(f, p, n-1)

do_n(print, "hi", 12)



