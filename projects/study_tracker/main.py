def add_note():
    note = input("Enter your study note: ")
    
    with open("notes.text", "a") as file:
        file.write(note + "\n")
        
        print("Note saved succesfully!")


def view_notes():
    try:
        with open("notes.txt", "r") as file:
            notes = file.readlines()
            
            if not notes:
                print("No notes found.")
            else:
                print("\n---Your Notes ---")
                for note in notes:
                    print(note.strip())
                    
    except FileNotFoundError:
        print("No notes file exists yet.")
        
    while True:
        print("\n=== Study Tracker ===")
        print("1. Add note")
        print("2. View Notes")
        print("3. Exit")
        
        choice = input("Choose an input: ")
        
        if choice == "1":
            add_note()
        
        elif choice == "2":
            view_notes()
            
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    view_notes()