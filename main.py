DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
MAX_PER_DAY = 2


def get_positive_number(message):
    while True:
        text = input(message)

        if text.isdigit():
            number = int(text)
            if number > 0:
                return number

        print("Invalid input! Please enter a positive whole number.")


def main():
    print("===== Classroom Timetable Generator =====")

    days = get_positive_number("Enter number of days (1 to 6): ")
    while days > 6:
        print("Invalid input! Days cannot be more than 6.")
        days = get_positive_number("Enter number of days (1 to 6): ")

    periods_per_day = get_positive_number("Enter periods per day: ")
    number_of_subjects = get_positive_number("Enter number of subjects: ")

    subjects = {}

    for i in range(number_of_subjects):
        while True:
            name = input("Enter name of subject " + str(i + 1) + ": ").strip()
            if name == "":
                print("Invalid input! Name cannot be empty.")
            elif name.lower() in [subject.lower() for subject in subjects]:
                print("Invalid input! This subject is already entered.")
            else:
                break

        periods = get_positive_number("Enter weekly periods for " + name + ": ")
        subjects[name] = periods

    total_slots = days * periods_per_day

    total_periods = 0
    for name in subjects:
        total_periods = total_periods + subjects[name]

    if total_periods != total_slots:
        print()
        print("Error: Total weekly periods (" + str(total_periods) +
              ") must equal available slots (" + str(total_slots) + ").")
        return

    max_possible = days * MAX_PER_DAY

    for name in subjects:
        if subjects[name] > max_possible:
            if days == 1:
                day_word = "day"
            else:
                day_word = "days"

            print()
            print("Timetable cannot be generated: " + name + " needs " +
                  str(subjects[name]) + " periods in " + str(days) + " " +
                  day_word + ", but the limit is " + str(MAX_PER_DAY) +
                  " per day.")
            return

    remaining = subjects.copy()
    timetable = []

    for day in range(days):
        day_subjects = []
        used_today = {}

        for period in range(periods_per_day):
            best_subject = None
            best_left = 0

            for name in remaining:
                if name in used_today:
                    times_today = used_today[name]
                else:
                    times_today = 0

                if remaining[name] == 0:
                    continue
                if times_today >= MAX_PER_DAY:
                    continue

                if remaining[name] > best_left:
                    best_subject = name
                    best_left = remaining[name]

            if best_subject is None:
                print()
                print("Timetable cannot be generated: constraints cannot be satisfied.")
                return

            day_subjects.append(best_subject)
            remaining[best_subject] = remaining[best_subject] - 1

            if best_subject in used_today:
                used_today[best_subject] = used_today[best_subject] + 1
            else:
                used_today[best_subject] = 1

        timetable.append(day_subjects)

    if any(periods != 0 for periods in remaining.values()):
        print("Error: Some subject periods remain unscheduled.")
        return

    print()
    print("----- Weekly Timetable -----")

    for day in range(days):
        line = ", ".join(timetable[day])
        print(DAY_NAMES[day] + ": " + line)


main()