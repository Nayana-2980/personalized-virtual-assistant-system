import datetime

class VirtualAssistant:

    def __init__(self):
        print("Welcome to Personalized Virtual Assistant")

    # store user information
    def save_user_info(self):
        name = input("Enter your name: ")
        age = input("Enter your age: ")

        with open("user_info.txt", "a") as file:
            file.write(f"Name: {name}, Age: {age}\n")

        print("User information saved successfully.")

    # set reminder
    def set_reminder(self):
        reminder = input("Enter your reminder: ")

        with open("reminders.txt", "a") as file:
            file.write(reminder + "\n")

        print("Reminder saved successfully.")

    # view reminders
    def view_reminders(self):
        try:
            with open("reminders.txt", "r") as file:
                print("\nYour Reminders:")
                print(file.read())
        except:
            print("No reminders found.")

    # show time
    def show_time(self):
        time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Current time:", time)


assistant = VirtualAssistant()

while True:

    print("\nCommands:")
    print("1. Save User Info")
    print("2. Set Reminder")
    print("3. View Reminders")
    print("4. Show Time")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        assistant.save_user_info()

    elif choice == "2":
        assistant.set_reminder()

    elif choice == "3":
        assistant.view_reminders()

    elif choice == "4":
        assistant.show_time()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")