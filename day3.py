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

