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

    
