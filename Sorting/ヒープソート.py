A=[3,4,1,2,4,78,3,4,56,76,1]
A_HEAP_SIZE=len(A)
def MAX_HEAPIFY(a,i):
    global A_HEAP_SIZE
    print(a)
    largest=i
    l=2*i
    r=2*i+1
    if l<=A_HEAP_SIZE and a[l-1]>a[i-1]:
        largest=l
    else:
        largest=i
    if r<=A_HEAP_SIZE and a[r-1]>a[largest-1]:
        largest=r
    if largest!=i:
        value=a[i-1]
        a[i-1]=a[largest-1]
        a[largest-1]=value
        MAX_HEAPIFY(a,largest)

def BUILD_MAX_HEAP(a):
    global A_HEAP_SIZE
    for i in range(A_HEAP_SIZE //2,0, -1):
        MAX_HEAPIFY(a,i)

def HEAPSORT(a):
    global A_HEAP_SIZE
    BUILD_MAX_HEAP(a)
    for i in range(A_HEAP_SIZE,1, -1):
        a[0], a[i-1] = a[i-1], a[0]
        A_HEAP_SIZE-=1
        MAX_HEAPIFY(a,1)
HEAPSORT(A)
print(A)