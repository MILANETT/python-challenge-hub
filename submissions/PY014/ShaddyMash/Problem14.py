
# Member records
members = [
    {"name": "Amina", "challenges_completed": 8, "minutes_studied": 240, "topics": ["Python", "SQL"]},
    {"name": "Brian", "challenges_completed": 5, "minutes_studied": 180, "topics": ["Python", "Statistics"]},
    {"name": "Carol", "challenges_completed": 10, "minutes_studied": 300, "topics": ["Python", "SQL", "Statistics"]},
    {"name": "David", "challenges_completed": 3, "minutes_studied": 90, "topics": ["Python", "Geography"]},
    {"name": "Esther", "challenges_completed": 7, "minutes_studied": 210, "topics": ["SQL", "Geography"]},
]


# QUESTION 1: reversed() displays records from last to first

reversed_list = list(reversed(members))
reversed_names = [m["name"] for m in reversed_list]

print("\nQUESTION 1")

for name in reversed_names:
    print(name)

print("Reversed names:", reversed_names)

# The original list stays the same
print("Original members:", members)


# QUESTION 2: iter() and next()

# Create an iterator from the members list
feed = iter(members)

print("\nQUESTION 2")

# Get the first three records one at a time
print(next(feed))
print(next(feed))
print(next(feed))

# Each next() moves to the following record


# QUESTION 3: Handling iterator exhaustion

# Create a fresh iterator
feed = iter(members)

print("\nQUESTION 3")

while True:
    # Get the next record or a message if none remains
    record = next(feed, "No more records")

    if record == "No more records":
        print(record)
        break

    print(record)

# The iterator remains exhausted
print(next(feed, "No more records"))


# QUESTION 4: Generator expression

# Select members who studied for at least 200 minutes
active = (m for m in members if m["minutes_studied"] >= 200)

print("\nQUESTION 4")

# Get the first qualifying member
print("First:", next(active))

# Display the remaining members
for member in active:
    print("Next:", member)

# The first member is not repeated because it was already used


# QUESTION 5: Community report

print("\nQUESTION 5: COMMUNITY REPORT")

# Display names in reverse order
print("Reverse names:", reversed_names)

# Number members starting from 1
print("Numbered members and challenges:")

for number, member in enumerate(members, start=1):
    print(number, member["name"], member["challenges_completed"])

# Convert minutes to hours and match them with names
names = [m["name"] for m in members]

hours = dict(zip(names, map(lambda m: m["minutes_studied"] / 60, members)))

print("Study hours:", hours)

# Get all topics without duplicates
topics = {topic for m in members for topic in m["topics"]}

print("Topics:", sorted(topics))

# Select members with 7+ challenges and sort highest first
top_members = sorted(
    filter(lambda m: m["challenges_completed"] >= 7, members),
    key=lambda m: m["challenges_completed"],
    reverse=True
)

print("Members with 7+ challenges:")

for member in top_members:
    print(member["name"], member["challenges_completed"])

# Add all completed challenges
print("Total challenges:", sum(m["challenges_completed"] for m in members))

# Check whether everyone studied for at least 90 minutes
print("Everyone studied at least 90 minutes:", all(m["minutes_studied"] >= 90 for m in members))
