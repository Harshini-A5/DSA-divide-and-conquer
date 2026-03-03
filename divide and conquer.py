'''DC-Divide and conquer
 time complexity very less
 space complexity reusability of same function or segregating into finite functions 
1  2  3  4
5  6  7  8
9  10 11 12
13 14 15 16
spiral order in close wise direction
     0  1  2  3
i=0  1  2  3  4
i=1  5  6  7  8
i=2  9 10 11  12
i=3 13 14 15  16

num=1
top=0
left=0
right=n-1
bottom=n-1
while left<=right and top<=bottom:
    top
    for top(left->right):
        matrix[i][top]=num
        num+=1
        top+=1
    right
    for right(top->bottom):
        matrix[i][top]=num
        num+=1
        right-=1
    bottom
    for bottom(right->left-1,-1):
        matrix[bottom][i]=num
        num+=1
    left
    for left(bottom->top-1,-1):
        matrix[i][left]=num
        left+=1'''
#code to print 2-d matrix in a spiral pattern using divide and conquer approach in a clockwise direction
'''n=int(input("enter the size:"))
matrix=[[0]*n for _ in range(n)]
print(matrix)
num=1
top=left=0
bottom=right=n-1
while left<=right and top<=bottom:
    for i in range(left,right+1):
        matrix[top][i]=num
        num+=1
    top+=1
    for i in range(top,bottom+1):
        matrix[i][right]=num
        num+1
    right-=1
    for i in range(right,left-1,-1):
        matrix[bottom][i]=num
        num+=1
    bottom-=1
    for i in range(bottom,top-1,-1):
        matrix[i][left]=num
        num+=1
    left+=1
print("the resultant matrix:")
for r in matrix:
    print(r)
print("not in a list:")
for i in matrix:
    print(*r)'''


#code to traverse q 2-d matrix in a spiral pattern using divide and conquer approach in a clockwise direction
'''r=int(input("enter the row:"))
c=int(input("enter the column"))
matrix=[]
print("enter elements:")
for i in range(r):
    row=list(map(int,input().split()))
    matrix.append(row)
top=left=0
right=r-1
bottom=c-1
while left<=right and top<=bottom:
    for i in range(left,right+1):
        print(matrix[top][i],end=" ")
    top+=1
    for i in range(top,bottom+1):
        print(matrix[i][right],end=" ")
    right-=1
    for i in range(right,left-1,-1):
        print(matrix[bottom][i],end=" ")
    bottom-=1
    for i in range(bottom,top-1,-1):
        print(matrix[i][left],end=" ")
    left+=1
print()
print("the resultant matrix:")

for r in matrix:
    print(r)
print("not in a list:")
for i in matrix:
    print(*i)'''

#code to print the diagonal elements and anti diagonal elements
'''r=int(input("enter the row:"))
c=int(input("enter the column"))
matrix=[]
print("enter elements:")
for i in range(r):
    row=list(map(int,input().split()))
    matrix.append(row)
top=left=0
right=r-1
bottom=c-1
for i in range(min(r,c)):
    print(matrix[i][i],end=" ")
print()
for i in range(min(r,c)):
    print(matrix[i][c-1-i],end=" ")'''

#code to print all diagonals
r=int(input("enter the row:"))
c=int(input("enter the column"))
matrix=[]
print("enter elements:")
for i in range(r):
    row=list(map(int,input().split()))
    matrix.append(row)
top=left=0
right=r-1
bottom=c-1
for d in range(r+c-1):
    for i in range(r):
        for j in range(c):
            if i+j==d:
                print(matrix[i][j],end=" ")
    print()
