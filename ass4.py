map=[1,2,3,4,5,6]
even = list(map(lambda x:x*2,filter(lambda x:x%2==0,map)))
print(even)
def my_map(func, lst):
    res = []
    for i in lst:
        x = func(i)
        res.append(x)
        print(x)
    def square(x):
        return x*x

