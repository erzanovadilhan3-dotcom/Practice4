def fun(m):
    for i in range(0,m+1):
        if i%12==0:
            yield i
n=int(input())
for i in fun(n):
    print(i,end=" ")