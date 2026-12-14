MIN_MARK = 0
MAX_MARK = 100

students = []


def get_grade(mark):
    """Return the letter grade for a mark. Boundaries are inclusive."""
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


def ask_name():
    """Ask for a non-empty name. Returns None if the user cancels with an empty entry."""
    while True:
        name = input("Student name (leave blank to cancel): ").strip()
        if not name:
            return None
        if any(ch.isdigit() for ch in name):
            print("  Name should not contain digits. Try again.")
            continue
        return name


def ask_mark():
    """Ask for a whole-number mark between MIN_MARK and MAX_MARK until valid."""
    while True:
        raw = input(f"Mark ({MIN_MARK}-{MAX_MARK}): ").strip()
        if not raw:
            print("  Mark cannot be empty. Try again.")
            continue
        try:
            mark = int(raw)
        except ValueError:
            print(f"  '{raw}' is not a whole number. Try again.")
            continue
        if mark < MIN_MARK or mark > MAX_MARK:
            print(f"  {mark} is out of range. Enter a mark from {MIN_MARK} to {MAX_MARK}.")
            continue
        return mark


def ask_yes_no(prompt):
    """Ask a yes/no question until the answer is y or n."""
    while True:
        answer = input(f"{prompt} (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please answer y or n.")


def add_student():
    """Ask for a student's name and mark, validate both, and store them."""
    name = ask_name()
    if name is None:
        print("Cancelled. No student added.")
        return

    already_there = any(s["name"].lower() == name.lower() for s in students)
    if already_there:
        print(f"  A student named '{name}' already exists.")
        if not ask_yes_no("  Add another student with the same name?"):
            print("Cancelled. No student added.")
            return

    mark = ask_mark()
    students.append({"name": name, "mark": mark})
    print(f"Added {name}: {mark} ({get_grade(mark)})")


def show_results():
    """Print an aligned table of name, mark, grade plus average, highest and lowest."""
    if not students:
        print("No students yet. Choose 'Add student' first.")
        return

    name_width = max(len("Name"), max(len(s["name"]) for s in students)) + 2

    print()
    print(f"{'Name':<{name_width}}{'Mark':>5}{'Grade':>8}")
    print("-" * (name_width + 13))
    for s in students:
        print(f"{s['name']:<{name_width}}{s['mark']:>5}{get_grade(s['mark']):>8}")
    print("-" * (name_width + 13))

    marks = [s["mark"] for s in students]
    average = sum(marks) / len(marks)
    print(f"Average: {average:.1f}    Highest: {max(marks)}    Lowest: {min(marks)}")
    print()


def show_menu():
    print("\n=== Student Grade Manager ===")
    print("1. Add student")
    print("2. Show results")
    print("3. Quit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            show_results()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Enter 1, 2 or 3.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")