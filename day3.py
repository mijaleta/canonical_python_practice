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
    