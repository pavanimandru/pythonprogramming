from functools import reduce
l=[5,10,15,20,25,30]
print(list(map(lambda x:x**2,l)))
print(list(filter(lambda x:x%5==0,l)))
print(reduce(lambda x,y:x+y,l))