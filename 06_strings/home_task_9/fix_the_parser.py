LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    # semantic: take all five characters of the time
    return line[0:5]


def get_user(line):
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]

    # semantic: lower() returns a new string
    user = user.lower()

    return user


def is_failed(line):
    # semantic: compare without case sensitivity
    return "FAILED" in line.upper()


def hide_first(user):
    # runtime: strings are immutable
    return "*" + user[1:]


print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
print(f"Length: {len(LINE)}")