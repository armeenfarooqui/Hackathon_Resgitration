#Name: Armeen farooqui 
#Period: Am 

# Store the workshop names in a tuple
workshops = ("Game Design", "AI Chatbots", "Robotics")

registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

checked_in = set()

# Ask for a student name and remove extra spaces
def get_name():
    name = input("Enter student name: ")
    name = name.strip()
    name = name.lower()
    return name


def show_workshops():
    print("1. Game Design")
    print("2. AI Chatbots")
    print("3. Robotics")


def choose_workshop():
    show_workshops()
    number = int(input("Enter workshop number: "))

    while number < 1 or number > 3:
        print("Invalid number.")
        number = int(input("Enter workshop number: "))

    return workshops[number - 1]

# Look up a student's workshop

def lookup():
    name = get_name()

    if name in registrations:
        print(registrations[name])
    else:
        print("Student not found.")


def check_in():
    name = get_name()

    if name in registrations and name not in checked_in:
        checked_in.add(name)
        print("Student checked in!")
    elif name in checked_in:
        print("Already checked in.")
    else:
        print("Student not found.")

# Show the attendance report

def attendance():
    missing = set(registrations) - checked_in

    print("Registered:", len(registrations))
    print("Checked in:", len(checked_in))
    print("Still waiting:", len(missing))

    for name in missing:
        print(name)


def remove_check_in():
    if checked_in:
        name = checked_in.pop()
        print(name, "was removed.")
    else:
        print("No check-ins to remove.")

# Remove one student from check-ins
def clear_check_ins():
    answer = input("Clear all check-ins? yes/no: ").strip().lower()

    if answer == "yes":
        checked_in.clear()
        print("All check-ins cleared.")
    elif answer == "no":
        print("Reset canceled.")
    else:
        print("Invalid answer.")


def register():
    name = get_name()

    if name in registrations:
        print("Already registered.")
    else:
        registrations[name] = choose_workshop()
        print("Student registered!")


def change_workshop():
    name = get_name()

    if name in registrations:
        registrations[name] = choose_workshop()
        print("Workshop changed!")
    else:
        print("Student not found.")


def workshop_report():
    workshop = choose_workshop()
    students = set()

    for name in registrations:
        if registrations[name] == workshop:
            students.add(name)

    arrived = students & checked_in

    print("Workshop:", workshop)
    print("Checked in:", len(arrived))

    for name in arrived:
        print(name)

    if not arrived:
        print("Nobody has checked in.")

while True:
    print("\n===== HACKATHON CHECK-IN =====")
    print("1. View Workshops")
    print("2. Look Up a Registration")
    print("3. Check In a Student")
    print("4. View Attendance Report")
    print("5. Remove One Check-In")
    print("6. Clear All Check-Ins")
    print("7. Register a New Student")
    print("8. Change a Student's Workshop")
    print("9. View Workshop Check-Ins")
    print("10. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        show_workshops()
    elif choice == "2":
        lookup()
    elif choice == "3":
        check_in()
    elif choice == "4":
        attendance()
    elif choice == "5":
        remove_check_in()
    elif choice == "6":
        clear_check_ins()
    elif choice == "7":
        register()
    elif choice == "8":
        change_workshop()
    elif choice == "9":
        workshop_report()
    elif choice == "10":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")


# REFLECTION QUESTIONS

# 1. A tuple is good because the workshops don't change.
# A list is better if we want to change them.

# 2. Registering adds a new student.
# Changing a workshop changes their workshop name.

# 3. Option 4 finds who is not checked in.
# Option 9 finds who is checked in for a workshop.

# 4. .pop() removes one student.
# We check if the set is empty so we don't get an error.

# 5. .clear() removes all check-ins.
# The student registrations stay there.