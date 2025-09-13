from functools import reduce

nums=list(range(1,1001))
even=list(filter(lambda x: x%2==0, nums))
odd=list(filter(lambda x: x%2!=0, nums))
def funct(limit):
    even_limit=filter(lambda x: x<=limit, even)
    return reduce(lambda x,y:x*y,even_limit,1)
res_odd=reduce(lambda x,y:x/2 +2+y, odd, 0.0)
result=reduce (lambda x,y:x+y, [funct(4), res_odd])
print(result)