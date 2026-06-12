def outer():
    a=1
    def inner():
        nonlocal a
        a=a+1  
        print(a)
    return inner
f=outer()
f()
f()    