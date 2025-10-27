A=[3,4,1,2,4,78,3,4,56,76,1]

def Partation(p,r):
    x=A[r-1]
    i=p-2
    for j in list(range(p-1,r-1)):
        if A[j]<=x:
            i+=1
            A[j],A[i]=A[i],A[j]
    A[i+1],A[r-1]=A[r-1],A[i+1]
    #最後に真ん中の値を出力
    return i+2

def QuickSort(p,r):
    if p<r:
        q=Partation(p,r)
        #真ん中の値は言わずとも真ん中にあるから無視する
        QuickSort(p,q-1)
        QuickSort(q+1,r)
        print(A)

QuickSort(1,len(A))
print(A)      