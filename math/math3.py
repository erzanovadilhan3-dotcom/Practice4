import math

n, a = map(float, input().split())
area = (n * a**2) / (4 * math.tan(math.pi / n))
print(int(area))