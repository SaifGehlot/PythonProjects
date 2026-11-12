import os
import csv

FILENAME = "contacts.csv"

if not os.path.exists(FILENAME):
  with open(FILENAME, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Phone", "Email"])

def add_contact():
  name = input("Enter name: ").strip()
  phone = input("Enter phone: ").strip()
  email = input("Enter email: ").strip()

  with open(FILENAME, "a", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([name, phone, email])
    print("\n" + "Contact added successfully ✅" + "\n")

def view_contact():
  with open(FILENAME, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    contactList = list(reader)

    for i, contact in enumerate(contactList, 1):
      print(f"{i}. {contact["Name"]} | {contact["Phone"]} | {contact["Email"]}")

  return contactList

def update_contact():
  pass

def delete_contact():
  deleteContact = input("Enter a contact number to delete it: ").strip()
  with open(FILENAME, "a", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    contactList = list(reader)




def search_contact():
  pass

def main():
  while True:
    print("\n" + "-" * 5 + " 📒 Contact Book " + "-" * 5 + "\n")
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Search Contact")
    print("6. Exit" + "\n")

    try:
      choice = int(input("Enter a choice (1-6): ").strip() + "\n")
      match choice:
        case 1:
          add_contact()
        case 2:
          view_contact()
        case 3:
          update_contact()
        case 4:
          delete_contact()
        case 5:
          search_contact()
        case 6:
          break
        case _:
          print("Enter a valid choice ❌")

    except ValueError:
      print("Enter a valid number ❌")


if __name__ == "__main__":
  main()

