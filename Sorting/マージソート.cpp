#include <iostream>
using namespace std;

int[] MERGE(int A[],int p,int q, int r){
        int n1=q-p+1;
        int n2=r-q;
        int L[n1+1];
        int R[n2+1];

        for (int i = 0; i < n1; i++) {
            L[i] = A[p - 1 + i];
        }
        L[n1]=999999;
        for (int j = 0; j < n2; j++) {
            R[j] = A[q + j];
        }
        R[n2]=999999;



        int i=1;
        int j=1;
        for(int k=p;k<=r;k++){
            if(L[i-1]<=R[j-1]){
                A[k-1]=L[j-1];
                j=j+1;
            } else{
                A[k-1]=R[j-1];
                j=j+1;
            }
        }
}

int MergeSort(int A[],p,r){
    if(p<r){
        int q=(p+r) /2;
        MergeSort(A,p,q);
        MergeSort(A,q+1,r);
        MERGE(A,p,q,r);
    }
}


int main(){
    //要素数は自動推定される
    int A[]={3,4,1,2,4,78,3,4,56,76,1};

    //要素数は使用メモリから計算するしかない
    int n=sizeof(A)/sizeof(A[0]);

    MergeSort(A,1,n);

    //最後にpythonのように出力してあげる
    cout << "A=[";
    for (int i = 0; i < n; ++i) {
        cout << A[i];
        if (i != n - 1) {
            cout << ",";
        }
    }
    cout << "]" << endl;

    
}