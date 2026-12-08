members = [
    {"name": "Amina", "challenges_completed": 8,
        "minutes_studied": 240, "topics": ["Python", "SQL"]},
    {"name": "Brian", "challenges_completed": 5,
        "minutes_studied": 180, "topics": ["Python", "Statistics"]},
    {"name": "Carol", "challenges_completed": 10, "minutes_studied": 300,
        "topics": ["Python", "SQL", "Statistics"]},
    {"name": "David", "challenges_completed": 3,
        "minutes_studied": 90, "topics": ["Python", "Geography"]},
    {"name": "Esther", "challenges_completed": 7,
        "minutes_studied": 210, "topics": ["SQL", "Geography"]},
]


# Question 1: Replaying the Activity Feed with reversed()
#: Display member names in reverse order.
member_names = [member["name"] for member in members]
rev_order = reversed(member_names)

# Convert into list
reversed_names = list(rev_order)
print(reversed_names)
# Output:
# ['Esther', 'David', 'Carol', 'Brian', 'Amina']

print(members)
# The original list has not changed.Reverse does not modify the dataset.

# Diff between reversing order and sorting
# Reversing changes the order that was initially there in the ist such that the 1st item
# noe becomes the last while sorting arranges records by either descending or ascending order.


print("Question 2")
# Question 2: Opening the Feed with iter() and next()
# Create an iterator and retrieve records one at a time.
member_iteration = iter(members)
print(next(member_iteration))
# {'name': 'Amina', 'challenges_completed': 8, 'minutes_studied': 240, 'topics': ['Python', 'SQL']}
print(next(member_iteration))
# {'name': 'Brian', 'challenges_completed': 5, 'minutes_studied': 180, 'topics': ['Python', 'Statistics']}
print(next(member_iteration))
# {'name': 'Carol', 'challenges_completed': 10, 'minutes_studied': 300, 'topics': ['Python', 'SQL', 'Statistics']}

# what changes in the iterator each time nect is called
# Each next() returns the current record and moves the iterator forward one position.


print("Question 3")
# Question 3: Handling the End of the Feed
# Process all records and demonstrate iterator exhaustion.
# 1. Create a fresh iterator from members
another_iter = iter(members)

while True:
    record = next(another_iter, None)
    if record is None:
        print("No more member records available.")
        break
    print(record["name"])

# Output
# Amina
# Brian
# Carol
# David
# Esther
# No more member records available.

after_exhausted = next(another_iter, "Feed complete: no records left")
print(after_exhausted)
# Output:
# Feed complete: no records left

# Iterator exhaustion
# Exhaustion means the iterator has no items left to return; next() keeps returning the default.

print("Question 4")
# Question 4: Processing a Selected Activity Stream
# Create and consume a generator for members with at least 200 study minutes.
atleast_200 = (m for m in members if m["minutes_studied"] >= 200)

first_member = next(atleast_200)
print("First qualified member:", first_member)
# Output:
# {'name': 'Amina', 'challenges_completed': 8, 'minutes_studied': 240, 'topics': ['Python', 'SQL']}

for member in atleast_200:
    print("Remaining qualified members:", member)
# Output:
# {'name': 'Esther', 'challenges_completed': 7, 'minutes_studied': 210, 'topics': ['SQL', 'Geography']}

# why consuming a generator or iterator changes what can be retrieved next.
# Each next() call advances an iterator or resumes a generator from its current state.
# The yielded item is consumed, so it will not be returned again by that same iterator.
# To retrieve the items again, create a fresh iterator or generator.


# Question 5: Phase 5 Consolidation Report
# Build the final report using suitable Phase 5 tools.
print('-'*45)
print("Final report")
print('-'*45)
reverse_names = [m["name"] for m in reversed(members)]

for idx, m in enumerate(members, start=1):
    print(f"{idx}. {m['name']} - {m['challenges_completed']} challenges")

study_hours = {m["name"]: m["minutes_studied"] / 60 for m in members}
print("No of study hours:", study_hours)
distinct_topics = sorted({topic for m in members for topic in m["topics"]})

print("Distinct Topics:", distinct_topics)
top_members = sorted(
    [m for m in members if m["challenges_completed"] >= 7],
    key=lambda m: m["challenges_completed"],
    reverse=True,
)

total_challenges = sum(m["challenges_completed"] for m in members)
print("Total challenges:", total_challenges)

all_at_least_90_mins = all(m["minutes_studied"] >= 90 for m in members)
print("If every student studied for atleast 90 minutes :", all_at_least_90_mins)
