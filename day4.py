"""
get the longest word isndie the text 
now i have written the function name and theni have inititaliezed the function
text to the list
"""

def longest_word(text):
    longestWord = ""
    listOFword = text.split()
    for word in listOFword:
        if len(word) > len(longestWord):
            longestWord = word
    return longestWord

print(longest_word("my name is miretu jaleta"))
"""
the following is lamda in python 
fro exmaple the finction that print the duble of the number
dou
""" 
def double(n):
    return n * 2
print(double(2))
double2 = lambda d: d * 3
print(double2(2) )