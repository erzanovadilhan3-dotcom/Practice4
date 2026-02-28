def fun(m):
    i=1
    while i<=m:
        yield i*i
        i+=1
N=int(input())
for i in fun(N):
    print(i,end=" ")
    