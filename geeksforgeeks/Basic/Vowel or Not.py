#include <bits/stdc++.h>
using namespace std;

int main() {
    char ch;
    cin >> ch;

    // code 
    ch = tolower(ch);
    
    if (ch== 'a' || ch ==  'e' || ch == 'i' || ch == 'u' || ch =='o'){
        cout<<"true";
    }
    else{
        cout<<"false";
    }

    return 0;
}