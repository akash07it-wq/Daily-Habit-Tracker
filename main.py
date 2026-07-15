import json
import os

FILE_NAME = "habits.json"


# Load habits from file
def load_habits():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


# Save habits to file
def save_habits(habits):
    with open(FILE_NAME, "w") as file:
        json.dump(habits, file, indent=4)


# Add a new habit
def add_habit(habits):
    habit_name = input("\nEnter habit name: ")

    habit = {
        "name": habit_name,
        "completed": False
    }

    habits.append(habit)
    save_habits(habits)

    print("✅ Habit added successfully!\n")


# View habits
def view_habits(habits):
    if len(habits) == 0:
        print("\nNo habits found.\n")
        return

    print("\n------ YOUR HABITS ------")

    for i, habit in enumerate(habits, start=1):
        if habit["completed"]:
            status = "✔ Completed"
        else:
            status = "✘ Pending"

        print(f"{i}. {habit['name']} - {status}")

    print()


# Main Menu
def main():

    habits = load_habits()

    while True:

        print("===================================")
        print("      DAILY HABIT TRACKER")
        print("===================================")
        print("1. Add Habit")
        print("2. View Habits")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_habit(habits)

        elif choice == "2":
            view_habits(habits)

        elif choice == "3":
            print("\nThank you for using Daily Habit Tracker!")
            break

        else:
            print("\nInvalid Choice! Please try again.\n")


if __name__ == "__main__":
    main()