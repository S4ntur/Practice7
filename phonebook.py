import csv
from connect import conn, cur


def insert_from_csv(filename):
    with open(filename, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                cur.execute(
                    "INSERT INTO phonebook (username, first_name, phone) VALUES (%s, %s, %s)",
                    (row['username'], row['first_name'], row['phone'])
                )
                conn.commit()
                print(f"Added: {row['username']}")
            except Exception as e:
                conn.rollback()
                print(f"Skipped {row['username']}: {e}")


def insert_from_console():
    username   = input("Username   : ")
    first_name = input("First name : ")
    phone      = input("Phone      : ")
    try:
        cur.execute(
            "INSERT INTO phonebook (username, first_name, phone) VALUES (%s, %s, %s)",
            (username, first_name, phone)
        )
        conn.commit()
        print("Contact added.")
    except Exception as e:
        conn.rollback()
        print(f"Error: {e}")


def update_contact():
    username = input("Username to update: ")
    print("1) First name  2) Phone")
    choice = input("What to change? ")
    if choice == "1":
        new_value = input("New first name: ")
        cur.execute("UPDATE phonebook SET first_name = %s WHERE username = %s", (new_value, username))
    elif choice == "2":
        new_value = input("New phone: ")
        cur.execute("UPDATE phonebook SET phone = %s WHERE username = %s", (new_value, username))
    else:
        print("Invalid choice.")
        return
    conn.commit()
    print("Updated." if cur.rowcount else "User not found.")


def query_contacts():
    print("1) All  2) By name  3) By phone prefix")
    choice = input("Filter: ")
    if choice == "1":
        cur.execute("SELECT * FROM phonebook ORDER BY username")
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
        print(f"\n{'ID':<5} {'Username':<20} {'First Name':<15} {'Phone'}")
        print("-" * 55)
        for row in rows:
            print(f"{row[0]:<5} {row[1]:<20} {row[2]:<15} {row[3]}")
    else:
        print("No results.")


def delete_contact():
    print("1) By username  2) By phone")
    choice = input("Delete by: ")
    if choice == "1":
        value = input("Username: ")
        cur.execute("DELETE FROM phonebook WHERE username = %s", (value,))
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