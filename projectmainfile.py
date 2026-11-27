DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
MAX_PER_DAY = 2  # a subject can appear at most this many times in one day


def get_number(message, max_value=None):
    """Ask until the user enters a positive whole number (not above max_value, if given)."""
    while True:
        text = input(message)
        if text.isdigit() and int(text) > 0:
            number = int(text)
            if max_value is None or number <= max_value:
                return number
        print("Invalid input! Please enter a valid positive whole number.")


def main():
    print("===== Classroom Timetable Generator =====")

    # ----- Take inputs -----
    days = get_number("Enter number of days (1 to 6): ", 6)
    periods_per_day = get_number("Enter periods per day: ")
    subject_count = get_number("Enter number of subjects: ")

    subjects = {}  # {subject name: weekly periods}
    for i in range(subject_count):
        while True:
            name = input(f"Enter name of subject {i + 1}: ").strip()
            if name == "":
                print("Invalid input! Name cannot be empty.")
            elif name.lower() in [s.lower() for s in subjects]:
                print("Invalid input! This subject is already entered.")
            else:
                break
        subjects[name] = get_number(f"Enter weekly periods for {name}: ")

    # ----- Check that a timetable is possible -----
    total_slots = days * periods_per_day
    total_periods = sum(subjects.values())
    if total_periods != total_slots:
        print(f"\nError: Total weekly periods ({total_periods}) must equal available slots ({total_slots}).")
        return

    for name, periods in subjects.items():
        if periods > days * MAX_PER_DAY:
            print(f"\nTimetable cannot be generated: {name} needs {periods} periods "
                  f"in {days} day(s), but the limit is {MAX_PER_DAY} per day.")
            return

    # ----- Build the timetable -----
    remaining = subjects.copy()  # periods still left to place for each subject
    timetable = []

    for day in range(days):
        today = []  # subjects placed so far today

        for period in range(periods_per_day):
            # Subjects that still have periods left and haven't hit today's limit
            options = [name for name in remaining
                       if remaining[name] > 0 and today.count(name) < MAX_PER_DAY]

            if not options:
                print("\nTimetable cannot be generated: constraints cannot be satisfied.")
                return

            # Pick the subject with the most periods left
            best = max(options, key=remaining.get)
            today.append(best)
            remaining[best] -= 1

        timetable.append(today)

    # ----- Show the result -----
    print("\n----- Weekly Timetable -----")
    for day in range(days):
        print(DAY_NAMES[day] + ": " + ", ".join(timetable[day]))


main()
