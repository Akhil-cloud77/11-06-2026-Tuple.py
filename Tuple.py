# Tuple of cities
cities = ("Hyderabad", "Mumbai", "Chennai", "Delhi", "Bangalore")

# First and last city
def cities_name(c):
    return c[0], c[-1]

print(cities_name(cities))


# Students and marks
students = (
    ("John", 85),
    ("Alice", 92),
    ("Bob", 78)
)

# Sort student names
def names(s):
    n = []
    for i in s:
        n.append(i[0])
    return tuple(sorted(n))

print(names(students))


# Tuple unpacking
def values(t):
    a, b, c = t
    print(a)
    print(b)
    print(c)

values((10, 20, 30))
