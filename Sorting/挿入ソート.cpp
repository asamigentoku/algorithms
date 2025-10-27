#include <iostream>
using namespace std;

int main(){
    //要素数は自動推定される
    int A[]={3,4,1,2,4,78,3,4,56,76,1};

    //要素数は使用メモリから計算するしかない
    int n=sizeof(A)/sizeof(A[0]);

    for(int j=2;j<=n;j++){
        int key=A[j-1];
        int i=j-1;
        while(i>0 && A[i-1]>key){
            A[i]=A[i-1];
            i=i-1;
        }
        A[i]=key;
    }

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