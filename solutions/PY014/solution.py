"""Reference solution for PY014 — The Community Activity Feed."""

members = [
    {"name": "Amina", "challenges_completed": 8, "minutes_studied": 240, "topics": ["Python", "SQL"]},
    {"name": "Brian", "challenges_completed": 5, "minutes_studied": 180, "topics": ["Python", "Statistics"]},
    {"name": "Carol", "challenges_completed": 10, "minutes_studied": 300, "topics": ["Python", "SQL", "Statistics"]},
    {"name": "David", "challenges_completed": 3, "minutes_studied": 90, "topics": ["Python", "Geography"]},
    {"name": "Esther", "challenges_completed": 7, "minutes_studied": 210, "topics": ["SQL", "Geography"]},
]


# Question 1: Replaying the Activity Feed with reversed()

print("QUESTION 1: REVERSED ACTIVITY FEED")

names = list(map(lambda member: member["name"], members))
reversed_names = list(reversed(names))

print("Names in reverse order:", reversed_names)
print("Original members list:", members)
print("Original names:", names)


# Question 2: Opening the Feed with iter() and next()

print("\nQUESTION 2: RETRIEVING THE FIRST THREE RECORDS")

member_iterator = iter(members)

for position in range(1, 4):
    record = next(member_iterator)
    print(f"Record {position}: {record}")


# Question 3: Handling the End of the Feed

print("\nQUESTION 3: PROCESSING THE FEED UNTIL EXHAUSTION")

member_iterator = iter(members)

while True:
    record = next(member_iterator, None)

    if record is None:
        print("The activity feed has been exhausted.")
        break

    print(record)

print("Another retrieval attempt:", next(member_iterator, None))


# Question 4: Processing a Selected Activity Stream

print("\nQUESTION 4: MEMBERS WITH AT LEAST 200 STUDY MINUTES")

active_members = (
    member for member in members
    if member["minutes_studied"] >= 200
)

while True:
    record = next(active_members, None)

    if record is None:
        print("No more qualifying members.")
        break

    print(
        f'{record["name"]}: '
        f'{record["minutes_studied"]} minutes'
    )


# Question 5: Phase 5 Consolidation Report

print("\nQUESTION 5: COMMUNITY ACTIVITY REPORT")

print("\n1. Member names in reverse order:")
print(list(reversed(names)))

print("\n2. Numbered member challenge counts:")
challenge_counts = [
    member["challenges_completed"] for member in members
]

for position, (name, count) in enumerate(
    zip(names, challenge_counts),
    start=1
):
    print(f"{position}. {name}: {count} challenges")

print("\n3. Study hours by member:")
study_hours = {
    member["name"]: member["minutes_studied"] / 60
    for member in members
}
print(study_hours)

print("\n4. Distinct community topics:")
distinct_topics = {
    topic
    for member in members
    for topic in member["topics"]
}
print(distinct_topics)

print("\n5. Members with at least 7 completed challenges:")
qualified_members = sorted(
    filter(
        lambda member: member["challenges_completed"] >= 7,
        members
    ),
    key=lambda member: member["challenges_completed"],
    reverse=True
)

for member in qualified_members:
    print(
        f'{member["name"]}: '
        f'{member["challenges_completed"]} challenges'
    )

print("\n6. Total challenges completed:")
total_challenges = sum(
    map(lambda member: member["challenges_completed"], members)
)
print(total_challenges)

print("\n7. Did every member study for at least 90 minutes?")
everyone_met_minimum = all(
    member["minutes_studied"] >= 90
    for member in members
)
print(everyone_met_minimum)
