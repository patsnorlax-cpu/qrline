a = [0] * 1000
b = 1

a[b-1] = int(input())

while a[b-1] > 0:
    a[b] = int(input())
    b = b + 1

for i in range(b + 1):
    if a[i] == 0:
        break
    else:
        print(a[i], end='')
