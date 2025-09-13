
def power_function(exponent):
    return lambda bases: bases**exponent
def funct(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("Input must be a non-negative integer.")
    return map(power_function, range(n))
def factorial(y):
    if y==0 or y==1:
        return 1
    return y*factorial(y-1)
def exp_taylor(x,n):
    funcs = funct(n+1)
    power=list(f(x) for f in funcs)
    return sum(power[i]/factorial(i) for i in range(n+1))
if __name__ == "__main__":
    print("Enter x:")
    x = float(input())
    print("Enter max power:")
    n = int(input())

    approx = exp_taylor(x, n)
    print(approx)
if __name__ == "__main__":
    print("Enter number of powers:")
    x=int(input())
    result=funct(x)
    print("Enter base:")
    base = int(input())
    values=tuple(f(base) for f in result)
    print(type(result))
    print(values)








