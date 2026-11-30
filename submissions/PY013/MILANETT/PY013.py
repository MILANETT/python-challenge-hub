"""PY013 — The Community Performance Report.

Complete the questions in the PY013 challenge README.
Use the supplied member records as your starting data.
"""

members = [
    {"name": "Amina", "challenges_completed": 8, "minutes_studied": 240},
    {"name": "Brian", "challenges_completed": 5, "minutes_studied": 180},
    {"name": "Carol", "challenges_completed": 10, "minutes_studied": 300},
    {"name": "David", "challenges_completed": 3, "minutes_studied": 90},
    {"name": "Esther", "challenges_completed": 7, "minutes_studied": 210},
]


# Question 1: Ranking Members with sorted()
# TODO: Sort members by challenges completed and study time.
#Members sorted in descending order of challenges completed
members_challenges_rank = sorted(members, key=lambda m: m["challenges_completed"], reverse=True)
#Members sorted in ascending order of minutes studied
members_minutes_rank = sorted(members, key=lambda m: m["minutes_studied"])

print("--- Question 1: Rankings ---")
print("Descending by challenges:", [(m["name"], m["challenges_completed"]) for m in members_challenges_rank])
print("Ascending by minutes    :", [(m["name"], m["minutes_studied"]) for m in members_minutes_rank])
#Reverse argument tells the sorted() function to arrange the details in descending order instead of the default
# ascending order. The key argument specifies the sorting criteria to use


# Question 2: Checking Conditions with any() and all()
# TODO: Check the requested conditions across the membership.
#Has any member studied for 300 minutes or more?
has_member_studied_300_or_more=any(member["minutes_studied"]>=300 for member in members)
#Has every member has completed at least three challenges
all_completed_3_challenges= all(member["challenges_completed"]>=3 for member in members)
#Has any member completed at least 10 challenges and has every member studied for at least 90 minutes
check_3=any(member["challenges_completed"]>=10 for member in members) and all(member["minutes_studied"]>=90 for member in members)

print("\n--- Question 2: Conditions ---")
print("Studied >= 300 mins (any):", has_member_studied_300_or_more)
print("Completed >= 3 chals (all):", all_completed_3_challenges)
print("Any >= 10 chals AND All >= 90 mins:", check_3)
#any() checks for the first value that admits the True boolean value and returns True and if none does so it
# returns False while all() looks the first value that admits False and if none is found it returns True
# otherwise it returns False

# Question 3: Finding Extremes with min() and max()
# TODO: Define key functions and identify the required members.
#member who completed the fewest challenges
fewest_challenges=min(members,key=lambda t: t["challenges_completed"])
#member who studied for the most minutes
most_minutes=max(members,key=lambda t: t["minutes_studied"])
#Display the names and relevant values of the identified members
print("\n--- Question 3: Extremes ---")
print(f"Fewest Challenges : {fewest_challenges['name']} ({fewest_challenges['challenges_completed']} challenges)")
print(f"Most Minutes      : {most_minutes['name']} ({most_minutes['minutes_studied']} minutes)")
#The key argument is useful when comparing dictionaries to specify that we are using the items in sorting



# Question 4: Calculating Totals with sum()
# TODO: Calculate the total challenges, total study time, and average study time.
#the total number of challenges completed by all members
total_challenges_completed=sum(member["challenges_completed"] for member in members)
#total study time in minutes
total_minutes_studied=sum(member["minutes_studied"] for member in members)
#average study time per member using the total study time and the number of members
average_minutes_studied=total_minutes_studied/len(members)

print("\n--- Question 4: Totals ---")
print(f"Total Challenges : {total_challenges_completed}")
print(f"Total Minutes    : {total_minutes_studied}")
print(f"Average Minutes  : {average_minutes_studied:.1f}")

# Question 5: Integrated Community Report
# TODO: Produce the consolidated report using the functions from this challenge.
print("\n" + "=" * 50)
print("         COMMUNITY PERFORMANCE REPORT")
print("=" * 50)

print("\n1. Member Ranking (Highest to Lowest Challenges):")
for rank, member in enumerate(members_challenges_rank, start=1):
    print(f"   {rank}. {member['name']:<8} — {member['challenges_completed']} challenges ({member['minutes_studied']} mins)")

print("\n2. Community Benchmarks:")
print(f"   • At least one member studied >= 300 mins : {has_member_studied_300_or_more}")
print(f"   • All members completed >= 3 challenges   : {all_completed_3_challenges}")

print("\n3. Activity Extremes:")
print(f"   • Lowest Challenge Count : {fewest_challenges['name']} ({fewest_challenges['challenges_completed']})")
print(f"   • Highest Study Time     : {most_minutes['name']} ({most_minutes['minutes_studied']} mins)")

print("\n4. Community Totals:")
print(f"   • Total Challenges Completed : {total_challenges_completed}")
print(f"   • Total Study Time           : {total_minutes_studied} mins (Avg: {average_minutes_studied:.1f} mins/member)")

print("=" * 50)
