# fix_the_session.py
# This program reports a user's session time.

username = input("Username: ")

# runtime error fix: input() returns a string, so it must be converted to int for math.
total_seconds = int(input("Session length in seconds: "))

# semantic error fix: use floor division (//) instead of (/) to get whole minutes.
minutes = total_seconds // 60
seconds = total_seconds % 60

print("=" * 30)
# semantic error fix: missing the 'f' prefix before the string to evaluate {username}.
print(f"User: {username}")
# runtime error fix: convert minutes to str before concatenating with strings.
print("Session: " + str(minutes) + " min " + str(seconds) + " s")
print("=" * 30)