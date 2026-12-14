#Print a square star pattern.

for i in range(1,5):
    for j in range(1,5):
        print("*", end ="")
    print()

print("-----------------------")


#Print a square star pattern.

for i in range(1,6):
    for j in range(1,i+1):
        print("*",end= " ")
    print()

print("-----------------")

#Print an inverted right-angled triangle.
for i in range(5,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()

print("----------------")

#Q4. Print a left-aligned decreasing triangle.

for i in range(5, 0, -1):
    for j in range(5-i):
        print(" ", end=" ")
    for j in range(i):
        print("*", end=" ")
    print()

    print("-------------------")

#Q5. Print a square pattern using numbers.

for i in range(1,5):
    for j in range(1,5):
        print(i,end="")
    print()

print("--------------")

#6. Print the following pattern.


for i in range(1,6):
    for j in range(1,i+1):
        print(j,end="")
    print()

print("-----------------------")

for i in range(5,0,-1):
    for j in range(1,i+1):
        print(j,end= " ")
    print()

print("----------------------")


#Q8. Print the following pattern.

for i in range(1,6):
    for j in range(1,i+1):
        print(i,end="")
    print()

print("------------------")

#Q9. Print the reverse number pattern.

for i in range(5,0,-1):
    for j in range(6-i):
        print(i,end=" ")
    print()

print("------------------")

#10. Print continuous numbers.

num = 1
for i in range(1,5):
    for j in range(i):
        print(num,end=" ")
        num += 1
    print()

print("--------------------")

#Q11. Print a centered pyramid.

for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(2*i-1):
       print("*",end=" ")
    print()

print("-------------------")

#. Print an inverted pyramid.
for i in range(5,0,-1):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(2*i-1):
       print("*",end=" ")
    print()


print("---------------")

#Print a number pyramid

for i in range(1,5):
    for j in range(4-i):
        print(" ",end=" ")
    for k in range(2*i-1):
       print(i,end=" ")
    print()

print("-------------------")

#Q14. Print a diamond pattern.

for i in range(1,4):
    for j in range(3-i):
        print(" ",end=" ")
    for k in range(2*i-1):
       print("*",end=" ")
    print()
for i in range(2,0,-1):
    for j in range(3-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()
print("------------------")

#Print Floyd's triangle.

num = 1
for i in range(1,6):
    for j in range(1,i+1):
        print(num,end=" ")
        num += 1
    print()
print("----------------------------")

    #16 Print a hollow square.
for i in range(5):
        for j in range(5):
            if i == 0 or i == 4 or j ==0 or j==4:
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()

print("----------------------------")
    #17Print a hollow right triangle.

for i in range(1, 6):
    for j in range(i):
        if j == 0 or j == i-1 or i == 5:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

print("---------------------------------")

#18 Pascal's Triangle

for i in range(1,6):
    for j in range(1,i+1):
        print(chr(64+j),end=" ")
    print()

print("--------------------------")

#19 Print repeated alphabet pattern.
for i in range(1,6):
    for j in range(1,i+1):
        print(chr(64+i),end=" ")
    print()
print("-------------------")
#20 Print the following pattern.

num=65
for i in range(1,5):
    for j in range(i):
        print(chr(num),end=" ")
        num += 1
    print()
print("----------------------------")

# 21 Print an inverted alphabet pattern.

