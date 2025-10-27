A=[3,4,1,2,4,78,3,4,56,76,1]
def Merge(p,q,r):
    L=A[p-1:q]
    R=A[q:r]
    i=0
    j=0
    print(L)
    print(R)
    for k in range(p-1, r):
        if i >= len(L):
            A[k]=R[j]
            j += 1
        elif j >= len(R):
            A[k] = L[i]
            i += 1
        elif L[i] <= R[j]:
            A[k] = L[i]
            i += 1
        else:
            A[k] = R[j]
            j += 1
    print(A)

def MergeSort(p,r):
    if p<r:
        q=(p+r)//2
        MergeSort(p,q)
        MergeSort(q+1,r)
        Merge(p,q,r)
MergeSort(1,len(A))

print(A)