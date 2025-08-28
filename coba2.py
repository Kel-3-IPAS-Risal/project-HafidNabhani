arr = ["apel", "jeruk", "mangga", "pisang"]
for i in arr:
    print("saya",i)

arr = ["apel", 2, True, None, 9-90]
for i in arr:
    print("saya", i)
#perulangan dengan range
for j in range(0,3):
    print('apel', i)
for h in range(0,3):
    print('jeruk', h)  



    for i in range(0, 10):
        if i == 5:
            print('apel', i)
            continue
            print('jeruk')
        print('hai', i)



i = 1
while i <= 10:
    print('*' * i)
    i += 1



i = 1
n = 5

while i <= n:
    print(' ' * (n - i) + '*' * (2*i - 1))
    i += 1
