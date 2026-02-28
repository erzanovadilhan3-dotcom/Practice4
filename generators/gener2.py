def fun(m):
    i=0
    while i<=m:
        yield i
        i+=2
n=int(input())
for i in fun(n):
    print(i,end=",")