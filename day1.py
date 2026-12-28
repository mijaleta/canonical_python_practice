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
