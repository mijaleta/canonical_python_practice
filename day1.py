# the following is the function that return the square of the number and print
def square(number):
    return number * number

print("The square of the number '3' is ", square(3))

# the function that find how much a are found inside the given word

def count_a(word):
    total = 0
    for letter in word:
        if letter == "a":
            total +=1
    return total

# then the following outputs the above
print("There are", count_a("banana"), "a", "in the word banana" )

# the following is the basic python practice for the coding interview

city = "Addis Ababa"
print(city)

# step 2
age = 20
if age >= 18:
    print("adult")
else:
    print("child")

# step 2
# pass or fail
score = 70
if score >= 50:
    print("pass")
else:
    print("fail")

# step 3
# wether metrics
temp = 25
if temp >= 30:
    print("the wethere is hot")
elif temp >= 20:
    print("the wether is warm")
else:
    print("the wethere is cold")

# the following is for the mark grading

mark = 85
if mark >= 90:
    print("A")
elif mark >= 80:
    print("B")
else:
    print("C")

# printing the above
for i in range(3):
    print(i)

for i in range(6):
    if i == 0:
        continue
    print(i)

for i in range(1,6):
    print(i)

# adding up i the loop
total = 0
for i in range(1,3):
    total += 1
print(i)

# adding the numbers from the 1-10 togethere
total = 0
for i in range(1, 11):
    total += i
print(total)

numbers = [4,7,10]
print(numbers[0])
# printing the summation using the normal 
# for loop instead of the for range

numbers = [1,2,3,4,5,6,7,8,9,10]
total = 0
for n in numbers:
    total += n
print(total)

# the function that add all the elements of an array

def add_all(numbers):
    total = 0
    for number in numbers:
        total += number
    return total
print(add_all([4,7,10]))

# using the append in the list
result = []
result.append(4)
print(result)

# from the given array printing the array having the member greater than 10

def only_big(numbers):
    result = []
    for number in numbers:
        if number > 10:
            result.append(number)
    return result

print(only_big([5,12,8,20]))

# the function that makes every word in a list small letter

def lower_all(words):
    smallWords = []
    for word in words:
        
        smallWords.append(word.lower())
    return smallWords

print(lower_all(["Sara","ABEL"]))


# the dictionaries
counts = {"a": 1}
counts["a"] += 1
counts["b"] =  1
print(counts)

# check wether the key in the dictionar

nama = {
    "harka":2,
    "ija":1,
    2:2
}
print("eegee" in nama)
print(nama["harka"] in nama)

# listing letters and their number form the string 
# or simply changin the strign to dictionaries


def count_letters(word):
    counts = {}
    for letter in word:
        if letter in counts:
            counts[letter] += 1
        else:
            counts[letter] = 1
    return counts
print(count_letters("aab"))




"""
normal loop only brings the vlaue
enumarte the idnex and the value

"""

"""
how to write the fucntion
name onlyListValue
param word

"""
def onlyListValue(word):
    result = []
    for letter in word:
        result += letter
    return result
print(onlyListValue("miretu"))

# the followign is for the enumerate
def enumarateFucntion(word):
    for k,v in enumerate(word):
        print(k,v)

enumarateFucntion("miretu")

# what if i want in the from of the return 

def enumerateFucntionReturn(word):
    result = []
    for k, v in enumerate(word):
        result.append((k,v))
    return result
print(enumerateFucntionReturn("miretu"))
      



#  the following is just the practice for the abvoe 
#  for the nomrla loop 
def normalLoopP(word):
    result = []

    for letter in word:
        result += letter
    return result
print(normalLoopP("miiretu"))

# the followign is using teh enumearte 
# which is used for retuurning the key and vlaue

def enumerateFunction1(word):
    result = []
    for k,v in enumerate(word):
        result.append((k,v))
    return result
    
print(enumerateFunction1("miretu"))

# if return stop the loop 

def first_big(numbers):
    for n in numbers:
        if n > 10:
            return n
    return -1
print(first_big([1,3,11,3]))
print(first_big([1,3,3]))

# find postion of first letter that match postion of first letter
"""
iterate on the word 
compare each letter with the target 
then if you got it then returnthe index so i think 
i have to use the key value pair 
"""
def find_letter(word, target):
    for k, v in enumerate(word):
        if v == target:
            return k
    return -1
print(find_letter("banana", "n"))


# here what the count letter is doing 
# it is doing the following chaing the word to the
# key vlaue pai
""" write the finction 
2. make the where to save
then make in the form of the key to value i
here key is letter and value is number of the letter
then i want to return the dictioniere from the string 

so how to do this one it can be done inside the above 

how 

first iterate on the word 
add each letter to the dictionry 
return 


"""

# count 

# def count_letter1(word):
#     counts = {}
#     for letter in word:
#         if letter in counts:
#             counts[letter] += 1
#         else:
#             counts[letter] = 1
    
        




def first_unique(word):
    counts = count_letters(word)       # new line
    for k, v in enumerate(word):
        if counts[v] == 1:             # changed line
            return k
    return -1

print(first_unique("leetcode"))   # 0
print(first_unique("loveleet"))   # 1
print(first_unique("aabb"))       # -1


def first_unque1(word):
    counts = count_letters(word)
    for k, v in enumerate(word):
        if counts[v] == 1:
            return k
    return -1

print(first_unque1("loveleet"))   # 1
print(first_unque1("aabb"))       # -1


# count letters 
"""
the following is the one is for counting how 
much each letter in the given workd in 
key and vlaue pair it m eans it return the dictionries


"""
def count_letter4(word):
    result = {}
    for letter in word:
        if letter in result:
            result[letter] += 1
        else:
            result[letter] = 1
    return result
print(count_letter4("miretu"))

"""
the other one is enumrate is help us to get the key and vlaue index and vlaue from the array 
or the string so i can do inside the follloing 


"""
def exampleOfEnumerate(word):
    for i , v in enumerate(word):
        return i, v

print(exampleOfEnumerate("taku"))

def exampleOfEnumerate1(word):
    for i , v in enumerate(word):
        print(i,v)

exampleOfEnumerate1("taku")

"""
the other one is positition of first uniques letter 

using the ductionrie and string 



result  letter eg 0.
there is  a word then i change the word to the dictionries i see 
the first letter having the count of 1 

enumerate the strign 
then compare each with or the first one 
for i,v in enumrate(word)
   if dict1[v] == 1
   return ot


"""
def countletterm(word):
    result = {}
    for letter in word:
        if letter in result:
            result[letter] += 1
        else:
             result[letter]  = 1
    return result

def uniqueLetter(word):
    dict1 = countletterm(word)
    for i, v in enumerate(word):
        if dict1[v] == 1:
            return i
    return -1
print(uniqueLetter("aab"))


"""
chekc insdie the word if it has the letter repetition 
to do this one what i have to do 
i have to change the word into dictionriey then after that one what 
if there is count is one for any of the letter then 

to check how much 
if the repetioon or the word[]
"""
def countLetterForrep(word):
    result = {}
    for letter in word:
        if letter in result:
            result[letter] += 1
        else:
            result[letter] = 1
    return result
print(countLetterForrep('for'))

def repetitionCHecker(word):
    dicttionaryHolder = countLetterForrep(word)
    for letter in word:
        if dicttionaryHolder[letter] >= 2:
            return True
    return False

print(repetitionCHecker("aab"))


"""
the folllowignis the list of the dictionries


"""
users =[
   { "name":"miretu", "age":27},
   {"name":"taku", "age":30}
]

# so jsut to print the name of those users
for user in users:
    print(user["name"])

"""
the adult name it means the age is greater than 18

inserted is list of the users and output user greater than 18 of age 
so how to do this one 

itearte on the users 
result = []
if user[""age] >= 18:
resutl.append(user[name"])

"""

users =[
   { "name":"miretu", "age":27},
   {"name":"taku", "age":30}
]
def adult_names(users):
    result = []
    for user in users:
        if user["age"] >= 18:
            result.append(user["name"])
    return result
print(adult_names(users))


"""
the next challenge is to get the email of the people
input people output the email 

if the member of the people do not have  emial or empty skip it
and for those having just print

get_emails

for person in people:
 if person["email"]:
 resutl.append(email)


"""

people = [
    {"name": "Sara", "email": "sara@x.com"},
    {"name": "Abel", "email": ""},
    {"name": "John"},
]


def get_emails(people):
    result  = []
    for person in people:
        if person.get("email"):
            result.append(person["email"])
    return result
print(get_emails(people))


# remove the dupice word from teh given list 

"""

the following is how to do it 
input the array of the word
ouput  array of the removed duplciate words
 result = set()
for word in words:
result += result.add(word)

retun resu;

"""

def unique_sorted(words):
    result = set()
    for word in words:
        result.add(word)
    return sorted(result)
print(unique_sorted(["sara", "abel", "sara"]))

"""
the function that print the active and exitign email 



"""


"""
the one lowers the string 

"""

users = [
    {"email": "Sara@x.com", "active": True},
    {"email": "abel@x.com", "active": True},
    {"email": "sara@x.com", "active": True},
    {"email": "", "active": True},
    {"email": "john@x.com", "active": False},
    {"active": True},
]
def active_emails(users):
    result = set()
    for user in users:
        if user["active"]:
            if user.get("email"):
                result.add(user["email"].lower())
            
    return sorted(result)

print(active_emails(users))
            