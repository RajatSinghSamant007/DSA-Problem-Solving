#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
bool isVowel(char ch) {
ch = tolower(ch);

if(ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u')
return true;
else
return false;
}
};