"""PY014 — The Community Activity Feed.

Complete the questions in the PY014 challenge README.
Use the supplied member records as your starting data.
"""

members = [
    {"name": "Amina", "challenges_completed": 8, "minutes_studied": 240, "topics": ["Python", "SQL"]},
    {"name": "Brian", "challenges_completed": 5, "minutes_studied": 180, "topics": ["Python", "Statistics"]},
    {"name": "Carol", "challenges_completed": 10, "minutes_studied": 300, "topics": ["Python", "SQL", "Statistics"]},
    {"name": "David", "challenges_completed": 3, "minutes_studied": 90, "topics": ["Python", "Geography"]},
    {"name": "Esther", "challenges_completed": 7, "minutes_studied": 210, "topics": ["SQL", "Geography"]},
]


# Question 1: Replaying the Activity Feed with reversed()
print("Question 1: Replaying the Activity Feed with reversed()")
# TODO: Display member names in reverse order.
names_reversed=reversed([member["name"] for member in members])
#convert reversed-object to list and display
print(list(names_reversed))
#check if original members list has changed
print(members)
# AI ASSISTANCE: Added explicit confirmation answering whether the original members list changed.
# No, the original members list has not changed.

#Q. Explain the difference between reversing the order and sorting records.
#reversing the order puts the records in arrangement of the last position first sequentially to
# the first in that manner while sorting is arranging the records in a given criteria


# Question 2: Opening the Feed with iter() and next()
# TODO: Create an iterator and retrieve records one at a time.
#Members iterator
members_iterator=iter(members)
#retrieve and display first record
first_record=next(members_iterator)
print(first_record)
#retrieve and display next two records at a time
print(next(members_iterator))
print(next(members_iterator))

#Q.Explain what changes in the iterator each time next() is called
#The iterators size reduces by one since the retrieved item is consumed completely



# Question 3: Handling the End of the Feed
# TODO: Process all records and demonstrate iterator exhaustion.
#New iterator
members_iterator2=iter(members)
#Retrieve records one at a time
# AI ASSISTANCE: Replaced list() conversion (which prematurely exhausted the iterator) with a while loop using next()'s default argument to handle exhaustion without exception handling.
while True:
    record = next(members_iterator2, "No records remain")
    if record == "No records remain":
        print(record)
        break
    print(record)

#Q.Demonstrate what is returned when you call next() again after the iterator has been exhausted.
# AI ASSISTANCE: Added a direct call to next() with the default fallback message after the iterator was exhausted.
print(next(members_iterator2, "No records remain"))

#Q.Explain what iterator exhaustion means.
#Iterator exhaustion means an iterator object's content has all been consumed so retrieval yields nothing



# Question 4: Processing a Selected Activity Stream
# TODO: Create and consume a generator for members with at least 200 study minutes.
#creation
# AI ASSISTANCE: Updated generator expression to yield qualifying member records (using an 'if' filter) rather than True/False booleans.
members_200=(member for member in members if member["minutes_studied"]>=200)
#consuming first value
print(next(members_200))
#consuming the rest
# AI ASSISTANCE: Used a direct for-loop on the generator to consume the remaining items without calling list() first.
for record in members_200:
    print(record)

#Q. Explain why consuming a generator or iterator changes what can be retrieved next.
#Since on consumption of a value it is fully vanished from the object thus the next value in line
# moves becomes automatically the one to be retrieved



# Question 5: Phase 5 Consolidation Report
# TODO: Build the final report using suitable Phase 5 tools.
print("="*45)
print("\t\t The Community Activity Feed")
print("="*45)
# A list of member names in reverse record order.
# AI ASSISTANCE: Applied reversed() so the member names actually appear in reverse order.
print(f"\nMember names in reverse record order : {list(reversed([member['name'] for member in members]))}")

# A numbered list of members, starting from 1, with their challenge counts.
print(f"\nMembers with Challenge Count")
for index, (name, challenge_count) in enumerate(zip([member['name'] for member in members],[member['challenges_completed'] for member in members]),start=1):
    print(f"{index} : {(name,challenge_count)}")


# A dictionary mapping each member's name to their study time in hours.
study_time=dict(zip([member['name'] for member in members],[member['minutes_studied']/60 for member in members]))
print(f"\nMembers' Study Hours : {study_time}")

# All distinct learning topics represented in the community.
topics={topic for member in members for topic in member["topics"]}
print(f"\nAll Topics: {topics}")

# Members who have completed at least seven challenges, ordered from highest to lowest.
# AI ASSISTANCE: Added reverse=True to sorted() so the results order from highest to lowest instead of ascending.
print(f"\nMembers that have completed at least seven challenges(highest to lowest): {sorted(zip([member['name'] for member in members if member['challenges_completed']>=7],[member['challenges_completed'] for member in members if member['challenges_completed']>=7]), key=lambda record: record[1], reverse=True)}")


# The total number of challenges completed by the community.
print(f"\nTotal Number of challenges completed by the community : {sum([int(member['challenges_completed']) for member in members])}")

# Whether every member has studied for at least 90 minutes.
print(f"\nHas every member studied for at least 90 minutes : {all(member['minutes_studied']>=90 for member in members)}")