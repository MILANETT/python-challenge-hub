members = [
    {"name": "Amina", "challenges_completed": 8, "minutes_studied": 240},
    {"name": "Brian", "challenges_completed": 5, "minutes_studied": 180},
    {"name": "Carol", "challenges_completed": 10, "minutes_studied": 300},
    {"name": "David", "challenges_completed": 3, "minutes_studied": 90},
    {"name": "Esther", "challenges_completed": 7, "minutes_studied": 210},
]
#QUESTION 1 : Ranking members with sorted()
#Ranking in descending orded of challenges completed
sorted_members = sorted(members , key = lambda member: member["challenges_completed"],reverse=True)

for member in sorted_members:
    print(f"{member["name"]}: {member["challenges_completed"]} challenges")

#Output:
#Carol: 10 challenges
# Amina: 8 challenges
# Esther: 7 challenges
# Brian: 5 challenges
# David: 3 challenges

#Ranking in ascending order of minutes studied
no_of_mins = sorted(members , key = lambda  member:member["minutes_studied"])
for x in no_of_mins:
    print(f"{x["name"]}: {x["minutes_studied"]} minutes")

#Output:
# David: 90 minutes
# Brian: 180 minutes
# Esther: 210 minutes
# Amina: 240 minutes
# Carol: 300 minutes

#Purpose of reverse:
#Reverse changes the order from ascending which is the default order for sorted items to descending
#How key arg affects scoring:
#The key argument tells the sorted method what values to use when comparing each member

#QUESTION 2 - Checking conditions with any() and all()

more_300 = any(member["minutes_studied"]>=300 for member in members)
print(more_300)
#Output:
#True

atleast_3 = all(member["challenges_completed"] >= 3 for member in members)
print(atleast_3)
#Output:
#True

completed_10 = any(member["challenges_completed"] >= 10 for member in members)
print(completed_10)
#Output:
#True

studied_90 = all(member["minutes_studied"] >= 90 for member in members)
print(studied_90)
#Output:
#True

fewest_challenges = min(members, key = lambda member:member["challenges_completed"])
print(fewest_challenges)
#Output
#{'name': 'David', 'challenges_completed': 3, 'minutes_studied': 90}

most_minutes = max(members, key = lambda member:member["minutes_studied"])
print(most_minutes)
#Output:
#{'name': 'Carol', 'challenges_completed': 10, 'minutes_studied': 300}

#Why key arg is useful in comparing dictionaries 
#Key tells the max an min methods which values in the dictionaries to use 

#QUESTION 4 - Caluculating totals with sum()
total_completed = sum(member["challenges_completed"] for member in members)
print(total_completed)
#Output : 33

total_study_times = sum(member["minutes_studied"] for member in members)
print(total_study_times)
#Output: 1020

avg_study_time = total_study_times/len(members)
print(avg_study_time)
#Output: 204.0

#QUESTION 5 : INTEGRATED COMMUNITY REPORT
print("-"*45)
print("INTEGRATED COMMUNITY REPORT")
print("-"*45)
for member in sorted_members:
    print(f"{member["name"]}: {member["challenges_completed"]} challenges")

print("Whether any member has studied for at least 300 minutes :",more_300)
print("Whether all members have completed at least three challenges :",atleast_3)
print("Member with the lowest challenge count :",fewest_challenges)
print("Member with the highest study tiem :",most_minutes)
print("Total challenges completed :",total_completed)
print("Total study time across the community :",total_study_times)


