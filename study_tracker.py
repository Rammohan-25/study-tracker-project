import time

def start_session():
    subject = input("Enter subject you are studying: ")
    print(f"\n📚 Studying {subject}...")
    print("Press ENTER when you finish studying.")

    start_time = time.time()
    input()
    end_time = time.time()

    study_time = int((end_time - start_time) / 60)

    file = open("study_data.txt", "a")
    file.write(f"{subject},{study_time}\n")
    file.close()

    print(f"\n⏱️ You studied {subject} for {study_time} minutes.")
    print("✨ Great job! Keep learning!\n")


def view_report():
    try:
        file = open("study_data.txt", "r")
        lines = file.readlines()
        file.close()

        total_time = 0

        print("\n📊 STUDY REPORT")
        print("--------------------------")

        for line in lines:
            subject, minutes = line.strip().split(",")
            minutes = int(minutes)
            total_time += minutes
            print(f"{subject} : {minutes} minutes")

        print("--------------------------")
        print(f"Total Study Time: {total_time} minutes")

        if total_time >= 60:
            print("🔥 Amazing! You studied more than 1 hour today!")
        else:
            print("💡 Try to study at least 1 hour daily!")

    except FileNotFoundError:
        print("\nNo study sessions recorded yet.\n")


while True:
    print("\n🎓 STUDY TIME TRACKER")
    print("1. Start Study Session")
    print("2. View Study Report")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        start_session()

    elif choice == "2":
        view_report()

    elif choice == "3":
        print("👋 Keep learning! Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")