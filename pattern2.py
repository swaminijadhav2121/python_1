
for i in range(1,6):
    for j in range(i,6):
        print(chr(64+j),end=" ")
    print()

print("-------------------------")

for i in range(1,6):
    for j in range(6-i):
        print(chr(65+i),end=" ")
    print()

print("------------------------")

for i in range(5, 0, -1):
    for j in range(i, 6):
        print(chr(64+j), end=" ")
    print()

print("--------------------------")


for i in range(1,6):
    for j in range(i):
        print(chr(64+i+j),end=" ")
       
    print()

print("-------------------")

for i in range(5,0,-1):
    for j in range(1,i+1):
        print(chr(64+j),end=" ")
    print()

print("------------------------")

for i in range(5, 0, -1):
    for j in range(i, 0, -1):
        print(chr(64+j), end=" ")
    print()

print("------------------")
num = 65
for i in range(1,6):
    for j in range(i):
        print(chr(num),end=" ")
        num += 1
    print()

print("---------------------")

for i in range(1,6):
    for j in range(1,i+1):
        print(chr(64+i),end=" ")
    print()

for i in range(4,0,-1):
    for j in range(i):
        print(chr(64+i),end=" ")
    print()

print("----------------------------")

for i in range(1,5):
    for j in range(i):
        print(chr(64+i+j),end=" ")
    print()
for i in range(3,0,-1):
    for j in range(i):
        print(chr(64+7-i+j),end=" ")
    print()