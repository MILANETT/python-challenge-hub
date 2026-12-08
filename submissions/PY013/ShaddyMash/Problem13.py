
# Member records
members = [
    {"name": "Amina", "challenges_completed": 8, "minutes_studied": 240},
    {"name": "Brian", "challenges_completed": 5, "minutes_studied": 180},
    {"name": "Carol", "challenges_completed": 10, "minutes_studied": 300},
    {"name": "David", "challenges_completed": 3, "minutes_studied": 90},
    {"name": "Esther", "challenges_completed": 7, "minutes_studied": 210}
]


# QUESTION 1: Sorting members

# Sort challenges from highest to lowest
ranked = sorted(members, key=lambda m: m["challenges_completed"], reverse=True)

print("Challenges ranking:")
for m in ranked:
    print(m["name"], m["challenges_completed"])

# Sort study minutes from lowest to highest
study_rank = sorted(members, key=lambda m: m["minutes_studied"])

print("Study time ranking:")
for m in study_rank:
    print(m["name"], m["minutes_studied"])

# key chooses what to sort by
# reverse=True sorts from highest to lowest


# QUESTION 2: any() and all()

# Check if at least one member studied 300+ minutes
a = any(m["minutes_studied"] >= 300 for m in members)

# Check if everyone completed at least 3 challenges
b = all(m["challenges_completed"] >= 3 for m in members)

# Check if anyone completed at least 10 challenges
c = any(m["challenges_completed"] >= 10 for m in members)

# Check if everyone studied at least 90 minutes
d = all(m["minutes_studied"] >= 90 for m in members)

print("Studied 300+ minutes:", a)
print("Everyone completed 3+ challenges:", b)
print("Completed 10+ challenges:", c)
print("Everyone studied 90+ minutes:", d)

# any() checks if at least one condition is True
# all() checks if every condition is True


# QUESTION 3: min() and max()

# Find the member with the fewest challenges
lowest = min(members, key=lambda m: m["challenges_completed"])

# Find the member with the most study minutes
highest = max(members, key=lambda m: m["minutes_studied"])

print("Fewest challenges:", lowest["name"], lowest["challenges_completed"])
print("Most study minutes:", highest["name"], highest["minutes_studied"])

# key tells min() and max() which values to compare


# QUESTION 4: sum()

# Add all completed challenges
total_challenges = sum(m["challenges_completed"] for m in members)

# Add all study minutes
total_minutes = sum(m["minutes_studied"] for m in members)

# Divide total minutes by the number of members
average = total_minutes / len(members)

print("Total challenges:", total_challenges)
print("Total minutes:", total_minutes)
print("Average study time:", average)


# QUESTION 5: Community performance report

print("\nCOMMUNITY PERFORMANCE REPORT")

# Display members ranked by completed challenges
print("Challenge ranking:")
for m in ranked:
    print(m["name"], m["challenges_completed"])

# Display the results from Question 2
print("Anyone studied 300+ minutes:", a)
print("Everyone completed 3+ challenges:", b)

# Display members with the lowest and highest activity
print("Fewest challenges:", lowest["name"], lowest["challenges_completed"])
print("Most study minutes:", highest["name"], highest["minutes_studied"])

# Display the community totals
print("Total challenges:", total_challenges)
print("Total study minutes:", total_minutes)
