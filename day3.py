users = [
    {"name": "Sara", "city": "Adama"},
    {"name": "Abel", "city": "Hawassa"},
    {"name": "John", "city": "Adama"},
    {"name": "Taku", "city": ""},
    {"name": "Miretu"},
]
"""
input array of objects 
ouput object 
in the form of the key  is city and names is array

first iteratte over the array and get the objects
result is dictioniy 
then i have to find the key   if there i
i have got the key then what
i have checked if city in result  then what next 
then at key append 
isndie the if i have appeneded if there is alreay the key then what 

if there is no ke y add the key and also the vau

"""
# write names_by_city here
def names_by_city(users):
    result = {}
    for user in users:
        city = user.get("city")
        if not city:
            continue
        if city in result:
            result[city].append(user["name"])
        else:
            result[city] = [user["name"]]
    return result


    



assert names_by_city(users) == {"Adama": ["Sara", "John"], "Hawassa": ["Abel"]}
assert names_by_city([]) == {}
print("all passed")

"""
the following is how the json works in python 
i am going to take the text from the server and  then convert to the object and then 
oorint the name of the object
"""
import json

text ='{"name":"miretu", "age":27}'
# then to acess the name properties you have to change the text into the dictionary
user = json.loads(text)
print(user["name"])


text  = '{"city": "Adama", "people": 3}'
data = json.loads(text)

data["people"] += 1
print(data["people"])


"""

many users form the server
"""


"""
LOOP thriugh each user and print the name 

so here inside the above 

first change the text to the dictioniers 
change to the dictionry 

then no wthe reuslt is the list of dictionry 
got each object now 

"""

import json 
text = '[{"name": "Sara", "age": 25}, {"name": "Abel", "age": 17}]'
users = json.loads(text)

for user in users:
    print(user["name"])

"""
JUST PUTTING THE ABOVE ISNDE THE FUNCTION 
bring the text 
created the fucntion then what  change the text to the dictionries 
noe becom array of object
now i got one user
compare the age whose 18 or older 


result list 
"""
import json
text = '[{"name": "Sara", "age": 25}, {"name": "Abel", "age": 17}]'
 
def adult_names_from_json(text):
    result = []
    users = json.loads(text)
    for user in users:
        if user["age"] >= 18:
            result.append(user["name"])
    return result
print(adult_names_from_json(text))



try:
    number = int("33")
    print(number)
except ValueError:
    print("not a number")


import json

def safe_load(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None

print(safe_load('{"name":"miretu"}'))
print(safe_load('{"name":"shagge"'))
"""
class in python 

"""


class User():
    def __init__(self, name, age):
        self.name = name
        self.age = age
user1 = User("Miretu", 27)
print(user1.name)

"""
I am going to write the car that keeps brand and year

print brand and year 

to be done 

writ the class
class writingis finished

object 
"""


class Car:
    def __init__(self, brand, year):
        self.brand =  brand
        self.year = year


car1 = Car("Toyota", 2020)

print(car1.brand, car1.year)

class User2:
    def __init__(self,name, age):
        self.name = name
        self.age = age
    def is_adult(self):
        return self.age >= 18
sara = User2("Sara", 8)
print(sara.is_adult())


"""

to check oldness of the car year


create the class 
"""


class CarOldness:
    def __init__(self, name, year):
        self.name = name 
        self.year = year
    def is_old(self):
        return self.year < 2010
car1 = CarOldness("Toyota", 2020)
car2 = CarOldness("Lada", 20)
print(car1.is_old())
print(car2.is_old())


"""
the folllowingis changing the vlaue of the object

"""
class Counter:
    def __init__(self):
        self.total = 0 
    def add(self):
        self.total +=1

c = Counter()
c.add()
c.add()
print(c.total)

"""
the team that add the name 
"""
class Team:
    def __init__(self):
        self.members = []
    def add(self, name):
        self.members.append(name)
    def size(self):
        return len(self.members)
team = Team()
team.add("sara")
team.add("Abel")
print(team.members)
print(team.size())

"""
making the error yourself

"""

def set_age(age):
    if age < 0:
        raise ValueError("the age cannot be negative")
    return age

try:
    print(set_age(33))
except ValueError as e :
    print(e)

def withdraw(balance, amount):

    if amount > balance:
        raise ValueError("not enough money")
    return  balance-amount

print(withdraw(100, 30))    # 70

try:
    print(withdraw(100,500))
except ValueError as e:
    print(e)
def test_normal():
    assert withdraw(100,30) == 70
test_normal()


"""
the following is for testing 
perice time

amount = amount - amount * percent
"""
def discount(price , percent):
    price = price - price * (percent/100)
    return  price
print(discount(100,50))



def test_ten_percent():
    assert discount(100, 10) == 90

def test_half_price():
    assert discount(200, 50) == 100

def test_no_discount():
    assert discount(50, 0) == 50

    """
SPLIT AND JOIN IN PYTHON 
here is the difference of split and join in python 
split to change the text into list of words
join to change the list of words back to text 



    """

name = "my name is miretu jaleta"
print(name.split())
# the join is used to change the list to the text 

aboutMiretu  = ["miretu is located ", "in Addis Ababa"]
print(",".join(aboutMiretu))

"""wah
count of words in text it is 
input text 
output dictionry with how many each words appear 
so i have written the fucntion name then ihave written the reusl varibale 
then what i have to do the text now i have to change it to the list 
then i have chnaged to list 
if there is word insid ethe dictioary then add one if not 
just add as key and vlaue



"""
def count_words(text):
    word_to_list = text.lower().split()
    result = {}
    for word in word_to_list:
        if word in result:
            result[word] += 1
        else:
            result[word] = 1
    return result
print(count_words("my name is MY miretu"))






def test_count_words():
    assert count_words("the cat and The dog") == {"the": 2, "cat": 1, "and": 1, "dog": 1}

def test_count_words_empty():
    assert count_words("") == {}

"""

fidning the biggest number
name the function  the functiin name us biggest and it takes the array what next
variable or to be hold the biggest 

lets say biggest looped on the array 
then compare eith the initial and if the current one is greater than 
the initial replace the initial with the curren tbeing looped




"""

def biggest(numbers):
    biggest = 0
    for n in numbers:
        if n > biggest:
            biggest = n
    return biggest
print(biggest([2,4,99,3]))

print(max([233,41,1]))
""""
the one am going to do is the longest word
longest word in the text  i have written the function name and 
parameter is text what next then change the text to list 
text is changed to list of words
then what  length of each word use len and then change to the dictionare

input == text 

output == longest word 

so now i have to see length of each word and then in th fom of the diction
find lengt
in middle i have to put word to length  in the form of dictioniers

the thigns hsoul be returned is the word itself
i think it should be enumarte 
"""
def longest_word(text):
    list_of_words = text.split()
    longestword = ""
    for word in list_of_words:
        if len(word) > len(longestword):
            longestword = word

    return longestword

print(longest_word("my name is miretu jaleta"))







def test_longest_word():
    assert longest_word("I love programming today") == "programming"

def test_longest_word_tie():
    assert longest_word("cat dog") == "cat"

def test_longest_word_empty():
    assert longest_word("") == ""