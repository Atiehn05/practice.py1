#1
score=[[10,12,18],
       [15,17,20],
       [9,14,11]]

for i in score:
    sum=0
    for j in i:
        sum+=j
    print(f'sum:',sum)
#2        
score=[[10,12,18],
       [15,17,20],
       [9,14,11]]
for i in range(len(score)):
    
    print(f'max in {i}:',max(score[i]))  
#3
n=5
for i in range(n):
    for j in range(1,n+1):
        print(j,end=' ')
    print()
#4
n= [[10,12,18],
    [15,17,20],
    [9,14,11]]    
c=0
for i in n:
    for j in i:
        if j%2==0:
            c+=1
print(c)   
#5
n=[[1,0,1,1],
   [0,0,1,1],
   [1,1,1,0]]

'''for i in n:
    c=0
    for j in i:
        if j==0:
            c+=1
    print(f'number of absences:',c)'''  
for i in n:
    print(i.count(0))

#6
score=[[5,10,15],
       [2,8,4],
       [7,3,6]]

for i in range(3):
    sum=0
    for j in score:
        sum+=j[i] 
    print(sum)         