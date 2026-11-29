"""PY013 — The Community Performance Report: reference solution.

Run from the repository root:
    python solutions/PY013/solution.py
"""


members = [
    {"name": "Amina", "challenges_completed": 8, "minutes_studied": 240},
    {"name": "Brian", "challenges_completed": 5, "minutes_studied": 180},
    {"name": "Carol", "challenges_completed": 10, "minutes_studied": 300},
    {"name": "David", "challenges_completed": 3, "minutes_studied": 90},
    {"name": "Esther", "challenges_completed": 7, "minutes_studied": 210},
]


# Small functions make the values used by key= clear and reusable.

def get_challenges(member):
    """Return the number of challenges completed by a member."""
    return member["challenges_completed"]


def get_study_minutes(member):
    """Return the number of minutes studied by a member."""
    return member["minutes_studied"]


# Question 1: Ranking Members with sorted()

# sorted() creates a new list. reverse=True gives descending order.
ranked_by_challenges = sorted(members, key=get_challenges, reverse=True)

# The default order is ascending.
ranked_by_study_time = sorted(members, key=get_study_minutes)


# Question 2: Checking Conditions with any() and all()

# any() is True when at least one item meets the condition.
any_studied_300 = any(
    member["minutes_studied"] >= 300 for member in members
)

# all() is True only when every item meets the condition.
all_completed_3 = all(
    member["challenges_completed"] >= 3 for member in members
)

any_completed_10 = any(
    member["challenges_completed"] >= 10 for member in members
)

all_studied_90 = all(
    member["minutes_studied"] >= 90 for member in members
)


# Question 3: Finding Extremes with min() and max()

least_challenges_member = min(members, key=get_challenges)
most_study_time_member = max(members, key=get_study_minutes)


# Question 4: Calculating Totals with sum()

total_challenges = sum(
    member["challenges_completed"] for member in members
)

total_study_minutes = sum(
    member["minutes_studied"] for member in members
)

average_study_minutes = total_study_minutes / len(members)


# Question 5: Integrated Community Report

def display_report():
    """Display the requested community performance report."""
    print("COMMUNITY PERFORMANCE REPORT")
    print("=" * 32)

    print("\n1. Members ranked by completed challenges")
    for position, member in enumerate(ranked_by_challenges, start=1):
        print(
            f"{position}. {member['name']} — "
            f"{member['challenges_completed']} challenges"
        )

    print("\n1b. Members ordered by study time (ascending)")
    for member in ranked_by_study_time:
        print(f"{member['name']} — {member['minutes_studied']} minutes")

    print("\n2. Condition checks")
    print("Any member studied at least 300 minutes:", any_studied_300)
    print("All members completed at least 3 challenges:", all_completed_3)
    print("Any member completed at least 10 challenges:", any_completed_10)
    print("All members studied at least 90 minutes:", all_studied_90)

    print("\n3. Members with the extreme values")
    print(
        "Fewest challenges:",
        least_challenges_member["name"],
        f"({least_challenges_member['challenges_completed']})",
    )
    print(
        "Most study time:",
        most_study_time_member["name"],
        f"({most_study_time_member['minutes_studied']} minutes)",
    )

    print("\n4. Community totals")
    print("Total challenges completed:", total_challenges)
    print("Total study time:", total_study_minutes, "minutes")
    print("Average study time:", average_study_minutes, "minutes per member")


if __name__ == "__main__":
    display_report()
