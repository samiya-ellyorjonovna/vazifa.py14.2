son = int(input("Bita raqam kirit: "))
sanoq = 0

for i in range(1, son + 1):
    if i % 2 == 0:
        print(i)
        sanoq += 1
    if sanoq == 3:
        break
