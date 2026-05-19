import json
from datetime import datetime

FILE_NAME = "notes.json"

def load_notes():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    
    except:
        return []
    
    
def save_notes(notes):
    with open(FILE_NAME, "w") as file:
        json.dump(notes, file, indent=4)


def add_note():
    title = input("Enter note title: ")
    category = input("Enter category: ")
    content = input("Enter your study note: ")
    
    time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    note = {
        "title":title,
        "category":category,
        "content":content,
        "timestamp": time_stamp,
           
    }
    
    notes = load_notes()
    notes.append(note)  
    save_notes(notes)
    
    print("Note saved successfully!")
    

def view_notes():
    notes = load_notes()
    
    if not notes:
        print("No notes found.")
        return
    
    print("\n=== Your Notes ===")
    
    for index, note in enumerate(notes, start=1):
        print(f"\nNote #{index}")
        print(f"Title: {note["title"]}")
        print(f"Category: {note["category"]}")
        print(f"Conent: {note["content"]}")
        print(f"Created: {note["created"]}")
        
    while True:
        print("/n=== Study Tracker v2 ===")
        print("1. Add note")
        print("2. View notes")
        print("3. Exit")
        
        choice = input("Choose an option")
        
        if choice == 1:
            add_note()
        
        elif choice == 2:
            view_notes()
            
        elif choice == 3:
            print("Goodbye! ")
            break
        else:
            print(" Invalid option. ")

if __name__ == "__main__":
    add_note()