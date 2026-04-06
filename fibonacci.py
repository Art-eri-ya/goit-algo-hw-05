#outer function
def caching_fibonacci():
    cache = {}
    #inner function
    def fibonacci(n):
        if n == 0:
            return 0
        elif n == 1:
            return 1
        #check if value is already in the dict
        if n in cache:
            return cache[n]
        #calculating fibonacci number
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]
    return fibonacci

#check
fib = caching_fibonacci()
print(fib(10))
print(fib(15))