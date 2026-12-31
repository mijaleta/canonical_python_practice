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
    for user in users:
        total = 0
        if user["active"]:
            total += 1
    return total

people = [
    {"name": "Sara", "active": True},
    {"name": "Abel", "active": True},
    {"name": "John", "active": False},
]
print(count_active(people))   # should print 2