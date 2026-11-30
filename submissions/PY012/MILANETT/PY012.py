"""PY012 — The Community Progress Tracker.

Complete the questions in the PY012 challenge README.
Use the supplied collections as your starting data.
"""

members = ["Amina", "Brian", "Carol", "David", "Esther"]

challenges_completed = [8, 5, 10, 3, 7]

minutes_studied = [240, 180, 300, 90, 210]


# Question 1: Transforming Data with map()
# TODO: Convert study times from minutes into hours.
hours_studied = map(lambda x: x / 60, minutes_studied)
# Saving to a list so we can both display it and reuse it in Q5 without exhaustion
hours_list = list(hours_studied)
print(hours_list)
#A map returns a map iterator object that generates items one at a time and once fully exhausted, it becomes
# consumed that is why converting it to a list helps store the generated objects even after consumption

# Question 2: Filtering Records with filter()
# TODO: Identify members who have completed at least seven challenges.
# Zipping members with challenges_completed so filter returns member names, not just integers
at_least_seven = filter(lambda pair: pair[1] >= 7, zip(members, challenges_completed))
qualified_names = [name for name, count in at_least_seven]
print(qualified_names)
#Filter helps group items with the same attribute while map executes a function on an iterator without
# having to create another one at the moment

# Question 3: Combining Data with zip()
# TODO: Combine each member with their challenge count and study time.
ordered_dets = zip(members, challenges_completed, minutes_studied)
# Saving to a list so it stays reusable in Q5
ordered_dets_list = list(ordered_dets)
print(ordered_dets_list)
#Zip stops at the end of the smaller collection

# Question 4: Tracking Records with enumerate()
# TODO: Display the members with numbering that starts at 1.
numbered_list = []
for index, member in enumerate(members, start=1):
    numbered_list.append((index, member))
print(numbered_list)
#With enumerate, you can modify the index since it allows a tuple unpacking system while the counter based
# looping relies on the index as it is

# Question 5: Integrated Analytics Report
# TODO: Use the appropriate functions to produce the consolidated report.
# Reusing the lists created in Questions 1-4 instead of repeating operations
members_with_hours = zip(members, hours_list)

print("\n" + "=" * 45)
print("       LEARNING ANALYTICS TEAM REPORT")
print("=" * 45)

print("\n1. Members and Their Study Hours:")
for name, hrs in members_with_hours:
    print(f"   • {name:<8}: {hrs:.1f} hrs")

print("\n2. Members Who Completed >= 7 Challenges:")
print(f"   • {', '.join(qualified_names)}")

print("\n3. Consolidated Member Records (Name, Challenges, Minutes):")
for name, chals, mins in ordered_dets_list:
    print(f"   • {name:<8} | Challenges: {chals:<2} | Study Time: {mins} mins")

print("\n4. Numbered Member Directory:")
for index, name in numbered_list:
    print(f"   {index}. {name}")

print("=" * 45)