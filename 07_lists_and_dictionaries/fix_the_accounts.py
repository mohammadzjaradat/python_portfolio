# fix_the_accounts.py

EVENTS = [
    ("sara", "OK"),
    ("admin", "FAILED"),
    ("root", "FAILED"),
    ("admin", "FAILED"),
    ("sara", "FAILED"),
    ("admin", "OK"),
    ("omar", "OK")
]


def count_failures(events):
    """Return a dictionary: user -> number of failed logins."""

    # semantic: initialize counts before the loop
    counts = {}

    for user, status in events:
        if status == "FAILED":

            # runtime: initialize a new user's counter
            if user not in counts:
                counts[user] = 0

            counts[user] += 1

    return counts


def locked_users(counts, limit=2):
    """Return a sorted list of users with at least limit failures."""

    locked = []

    for user in counts:

        # semantic: include users with at least the limit
        if counts[user] >= limit:
            locked.append(user)

    # runtime: sort() returns None, so use sorted()
    return sorted(locked)


def all_users(events):
    """Return the set of every user in events."""

    users = set()

    for event in events:

        # semantic: username is at index 0
        users.add(event[0])

    return users


counts = count_failures(EVENTS)

for user in sorted(counts):
    print(f"{user}: {counts[user]} failed")

print("Locked:", ", ".join(locked_users(counts)))

users = all_users(EVENTS)

print("Users:", len(users))

print("Never failed:", ", ".join(sorted(users - set(counts))))