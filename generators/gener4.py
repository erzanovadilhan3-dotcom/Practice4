def square(x,y):
    for i in range(x,y+1):
        yield i**2
a,b=list(map(int,input().split()))
for i in square(a,b):
    print(i,end=" ")