users = [
    {"email": "Sara@x.com", "active": True},
    {"email": "abel@x.com", "active": True},
    {"email": "sara@x.com", "active": True},
    {"email": "", "active": True},
    {"email": "john@x.com", "active": False},
    {"active": True},
]

"""
it prints the active email of the above employees
"""

def active_emails(users):
    result = set()
    for user in users:
        if user["active"]:
            if user.get("email"):
                result.add(user.get("email").lower())
    return sorted(result)

print(active_emails(users))



def first_long(words, size):
    """Return the first word with MORE than size letters, or "" if there is none."""
    for word in words:
        if len(word) > size:
            return word
    return ""

print(first_long(["hi", "cat", "house"], 3))  

# d


def count_active(users):
    """Return how many users are active."""
    total = 0
    for user in users:
        if user["active"]:
            total += 1
    return total

people = [
    {"name": "Sara", "active": True},
    {"name": "Abel", "active": True},
    {"name": "John", "active": False},
]
print(count_active(people))   # should print 2


assert count_active(people) == 2
assert count_active([]) == 0
print("all passed")
# the next one is how count by city 

"""
input there is an array of users array of object 
output dictionier of city number of user do nto identiuf who is it  dictiarnier
first key and value fro 


how to do first 

"""
users = [
    {"name": "Sara", "city": "Adama"},
    {"name": "Abel", "city": "Hawassa"},
    {"name": "John", "city": "Adama"},
    {"name": "Taku", "city": ""},
    {"name": "Miretu"},
]

def count_by_city(users):
    result = {}
    for user in users:
        city = user.get("city")
        if not city:
            continue
        if city in result:
            result[city] += 1
        else:
            result[city] = 1
    return result
print(count_by_city(users))

"""
skip the user who does not have the city 
input is 
"""



teams = {"red": ["Sara"]}
teams["red"].append("Abel")     # add to the list that is already there
teams["blue"] = ["John"]        # make a new key with a new list
print(teams)   # {'red': ['Sara', 'Abel'], 'blue': ['John']}


"""
returnign the citionaries of the city and its employee 

it means city is key and list of users are the values

so how 

input array of object 
output obbject iwth the city and user with array 

for user in users 
for user

users = [
    {"name": "Sara", "city": "Adama"},
    {"name": "Abel", "city": "Hawassa"},
    {"name": "John", "city": "Adama"},
    {"name": "Taku", "city": ""},
    {"name": "Miretu"},
]

output 
{"Adama": ['sara', 'John'], "Hawassa": ['Abel']}
first got city or key 
here i got the city then what 

"""


team = {"red":["carrot","barbare"]}
# then adding the also tomato to the abvoe or to the the red
team["red"].append("tomato")
team["red"].append("qyser")
team["green"] = ["cabbagge"]


print(team)


"""
gtouping the city and with users 

users = [
    {"name": "Sara", "city": "Adama"},
    {"name": "Abel", "city": "Hawassa"},
    {"name": "John", "city": "Adama"},
    {"name": "Taku", "city": ""},
    {"name": "Miretu"},
]

ouptu look like

{
"Adama": ["sara", "John"],
"Hawassa": ["Abel"]

}

input array of users
 ouput  city to users name 

 so how to do this one 
 first get first user it means iterate on the users
 then i go to each user

 then  i have to create key city if there is no and 
 array of the users 
"""

users = [
    {"name": "Sara", "city": "Adama"},
    {"name": "Abel", "city": "Hawassa"},
    {"name": "John", "city": "Adama"},
    {"name": "Taku", "city": ""},
    {"name": "Miretu"},
]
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
print(names_by_city(users))


