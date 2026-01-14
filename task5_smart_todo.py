tasks = {}
habits = {}

def add_task():
    task = input("Enter task: ")
    tasks[task] = False

def mark_task_done():
    task = input("Enter task name: ")
    if task in tasks:
        tasks[task] = True

def add_habit():
    habit = input("Enter habit: ")
    habits[habit] = 0

def complete_habit():
    habit = input("Enter habit name: ")
    if habit in habits:
        habits[habit] += 1

def show_status():
    print("\nTasks:")
    for t, d in tasks.items():
        print(t, "Done" if d else "Pending")

    print("\nHabits:")
    for h, s in habits.items():
        print(h, "Streak:", s)

def main():
    while True:
        print("\n1 Add Task\n2 Mark Task Done\n3 Add Habit\n4 Complete Habit\n5 Status\n6 Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            mark_task_done()
        elif choice == "3":
            add_habit()
        elif choice == "4":
            complete_habit()
        elif choice == "5":
            show_status()
        elif choice == "6":
            break
main()

