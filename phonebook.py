import csv
from connect import conn, cur


def insert_from_csv(filename):
    with open(filename, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                cur.execute(
                    "INSERT INTO phonebook (first_name, last_name, phone) VALUES (%s, %s, %s)",
                    (row['first_name'], row['last_name'], row['phone'])
                )
                conn.commit()
                print(f"Added: {row['first_name']}")
            except Exception as e:
                conn.rollback()
                print(f"Skipped {row['first_name']}: {e}")


def insert_from_console():
    first_name   = input("First name   : ")
    last_name = input("Last name : ")
    phone      = input("Phone      : ")
    try:
        cur.execute(
            "INSERT INTO phonebook (first_name, last_name, phone) VALUES (%s, %s, %s)",
            (first_name, last_name, phone)
        )
        conn.commit()
        print("Contact added.")
    except Exception as e:
        conn.rollback()
        print(f"Error: {e}")


def update_contact():
    username = input("Contact to update: ")
    print("1) First name 2) Last name 3) Phone")
    choice = input("What to change? ")
    if choice == "1":
        new_value = input("New first name: ")
        cur.execute("UPDATE phonebook SET first_name = %s WHERE first_name = %s", (new_value, username))
    elif choice == "2":
        new_value = input("New last name: ")
        cur.execute("UPDATE phonebook SET last_name = %s WHERE first_name = %s", (new_value, username))
    elif choice == "3":
        new_value = input("New phone: ")
        cur.execute("UPDATE phonebook SET phone = %s WHERE first_name = %s", (new_value, username))
    else:
        print("Invalid choice.")
        return
    conn.commit()
    print("Updated." if cur.rowcount else "User not found.")


def query_contacts():
    print("1) All  2) By name  3) By phone prefix")
    choice = input("Filter: ")
    if choice == "1":
        cur.execute("SELECT * FROM phonebook ORDER BY id")
    elif choice == "2":
        name = input("First name: ")
        cur.execute("SELECT * FROM phonebook WHERE first_name ILIKE %s", (f"%{name}%",))
    elif choice == "3":
        prefix = input("Phone starts with: ")
        cur.execute("SELECT * FROM phonebook WHERE phone LIKE %s", (f"{prefix}%",))
    else:
        print("Invalid choice.")
        return
    rows = cur.fetchall()
    if rows:
        print(f"\n{'ID':<5} {'First Name':<20} {'Last Name':<15} {'Phone'}")
        print("-" * 55)
        for row in rows:
            print(f"{row[0]:<5} {row[1]:<20} {row[2]:<15} {row[3]}")
    else:
        print("No results.")


def delete_contact():
    print("1) By first name  2) By phone")
    choice = input("Delete by: ")
    if choice == "1":
        value = input("First name: ")
        cur.execute("DELETE FROM phonebook WHERE first_name = %s", (value,))
    elif choice == "2":
        value = input("Phone: ")
        cur.execute("DELETE FROM phonebook WHERE phone = %s", (value,))
    else:
        print("Invalid choice.")
        return
    conn.commit()
    print("Deleted." if cur.rowcount else "Not found.")


while True:
    print("\n1) Import CSV  2) Add contact  3) Update  4) Search  5) Delete  0) Exit")
    choice = input("Choice: ")
    if   choice == "1": insert_from_csv(input("CSV file path: "))
    elif choice == "2": insert_from_console()
    elif choice == "3": update_contact()
    elif choice == "4": query_contacts()
    elif choice == "5": delete_contact()
    elif choice == "0": break
    else: print("Invalid option.")

cur.close()
conn.close()