A=[3,4,1,2,4,78,3,4,56,76,1]
for j in list(range(1,len(A))):
    key=A[j]
    i=j-1
    while i>=0 and A[i]>key:
        A[i+1]=A[i]
        i=i-1
    A[i+1]=key
print(A)
            