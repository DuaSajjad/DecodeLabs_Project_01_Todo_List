# ==========================================================
# Project      : To-Do List Application
# Author       : Dua Sajjad
# Internship   : DecodeLabs
# Language     : Python
# ==========================================================

tasks = []


# ---------------- LOAD TASKS ---------------- #

def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                task = line.strip()
                if task:
                    tasks.append(task)
    except FileNotFoundError:
        pass


# ---------------- SAVE TASKS ---------------- #

def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")


# ---------------- SHOW TASKS ---------------- #

def show_tasks():

    print("\n" + "=" * 55)
    print("                 YOUR TASKS")
    print("=" * 55)

    if len(tasks) == 0:
        print("[INFO] No Tasks Available.")
    else:
        print(f"Total Tasks : {len(tasks)}\n")

        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

    print("=" * 55)


# ---------------- MAIN ---------------- #

load_tasks()

while True:

    print("\n" + "=" * 55)
    print("           TO-DO LIST APPLICATION")
    print("=" * 55)
    print("      Manage Your Daily Tasks Efficiently")
    print("=" * 55)

    print("\n--------------- MAIN MENU ----------------")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Clear All Tasks")
    print("7. About")
    print("8. Exit")
    print("------------------------------------------")

    try:
        choice = int(input("Enter Your Choice: "))

    except ValueError:
        print("[ERROR] Please Enter Numbers Only!")
        continue

    # ======================================================
    # ADD TASK
    # ======================================================

    if choice == 1:

        print("\n" + "=" * 55)
        print("                  ADD TASK")
        print("=" * 55)

        show_tasks()

        while True:

            task = input("\nEnter Your Task: ").strip()

            if task == "":
                print("[ERROR] Task Cannot Be Empty!")
                continue

            if task.lower() in [t.lower() for t in tasks]:
                print("[ERROR] Task Already Exists!")

            else:
                tasks.append(task)
                save_tasks()
                print("[SUCCESS] Task Added Successfully!")

            another = input("\nAdd Another Task? (Y/N): ").upper()

            if another == "Y":
                show_tasks()
                continue

            elif another == "N":
                break

            else:
                print("[ERROR] Invalid Choice!")
                break

    # ======================================================
    # VIEW TASKS
    # ======================================================

    elif choice == 2:
        show_tasks()
        input("\nPress Enter to Return to Main Menu...")

    # ======================================================
    # UPDATE TASK
    # ======================================================

    elif choice == 3:

        if len(tasks) == 0:
            print("[INFO] No Tasks Available.")

        else:

            while True:

                show_tasks()

                try:
                    update = int(input("Enter Task Number To Update: "))

                except ValueError:
                    print("[ERROR] Invalid Input!")
                    continue

                if 1 <= update <= len(tasks):

                    new_task = input("Enter New Task: ").strip()
                    if new_task == "":
                        print("[ERROR] Task Cannot Be Empty!")
                        continue
                    if new_task.lower() in [t.lower() for t in tasks if t != tasks[update - 1]]:
                        print("[ERROR] Task Already Exists!")
                        continue

                    if new_task == "":
                        print("[ERROR] Task Cannot Be Empty!")
                        continue

                    tasks[update - 1] = new_task
                    save_tasks()

                    print("[SUCCESS] Task Updated Successfully!")

                else:
                    print("[ERROR] Invalid Task Number!")

                another = input("\nUpdate Another Task? (Y/N): ").upper()

                if another == "Y":
                    continue
                else:
                    break

    # ======================================================
    # DELETE TASK
    # ======================================================

    elif choice == 4:

        if len(tasks) == 0:
            print("[INFO] No Tasks Available.")

        else:

            while True:

                if len(tasks) == 0:
                    print("[INFO] No Tasks Remaining.")
                    break

                show_tasks()

                try:
                    delete = int(input("Enter Task Number To Delete: "))

                except ValueError:
                    print("[ERROR] Invalid Input!")
                    continue

                if 1 <= delete <= len(tasks):

                    confirm = input("Are You Sure? (Y/N): ").upper()

                    if confirm == "Y":

                        removed = tasks.pop(delete - 1)
                        save_tasks()

                        print(f"[SUCCESS] '{removed}' Deleted Successfully!")

                    else:
                        print("Delete Cancelled.")

                else:
                    print("[ERROR] Invalid Task Number!")

                if len(tasks) == 0:
                    break

                another = input("\nDelete Another Task? (Y/N): ").upper()

                if another == "Y":
                    continue
                else:
                    break

    # ======================================================
    # SEARCH TASK
    # ======================================================

    elif choice == 5:

        if len(tasks) == 0:

            print("[INFO] No Tasks Available.")

        else:

            keyword = input("Enter Keyword: ").strip().lower()

            found = False

            print("\n" + "=" * 55)
            print("               SEARCH RESULTS")
            print("=" * 55)

            for index, task in enumerate(tasks, start=1):

                if keyword in task.lower():
                    print(f"{index}. {task}")
                    found = True

            if not found:
                print("No Matching Task Found.")
                input("\nPress Enter to Return to Main Menu...")

    # ======================================================
    # CLEAR ALL TASKS
    # ======================================================

    elif choice == 6:

        if len(tasks) == 0:

            print("[INFO] No Tasks Available.")

        else:

            confirm = input("Delete ALL Tasks? (Y/N): ").upper()

            if confirm == "Y":

                tasks.clear()
                save_tasks()

                print("[SUCCESS] All Tasks Deleted Successfully!")

            else:

                print("Operation Cancelled.")

    # ======================================================
    # ABOUT
    # ======================================================

    elif choice == 7:

        print("\n" + "=" * 55)
        print("                  ABOUT PROJECT")
        print("=" * 55)
        print("Project      : To-Do List Application")
        print("Author       : Dua Sajjad")
        print("Internship   : DecodeLabs")
        print("Language     : Python")
        print("=" * 55)
        input("\nPress Enter to Return to Main Menu...")
    # ======================================================
    # EXIT
    # ======================================================

    elif choice == 8:

        print("\n" + "=" * 55)
        print("        THANK YOU FOR USING")
        print("       TO-DO LIST APPLICATION")
        print()
        print("        Keep Learning 🚀")
        print("        Keep Growing 🌱")
        print("        Have a Great Day!")
        print("=" * 55)

        break

    # ======================================================
    # INVALID CHOICE
    # ======================================================

    else:

        print("[ERROR] Invalid Choice!")