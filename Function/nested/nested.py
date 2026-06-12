def outer():
    print("Hi I an outer function()")
    def inner():
        print("Hi I am inner function()")
    return inner
f=outer()        
f()