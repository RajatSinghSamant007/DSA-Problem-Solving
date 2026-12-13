#include <iostream>
using namespace std;

int main() {
    bool x, y;
    cin >> boolalpha >> x >> y;

    // code here
    bool p = x&&y , q = x||y , r = !x , s = !y;
    

    cout << (p ? "true" : "false") << " " << (q ? "true" : "false") << " "
         << (r ? "true" : "false") << " " << (s ? "true" : "false");

    return 0;
}