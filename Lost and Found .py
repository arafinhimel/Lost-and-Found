#   LOST & FOUND MANAGEMENT SYSTEM

lost_items = []
found_items = []

# Function to report a lost item
def report_lost_item():
    print("\n===== REPORT LOST ITEM =====")

    item_name = input("Enter item name: ")
    location = input("Where did you lose it? ")
    date = input("Enter date: ")
    description = input("Enter description: ")
    owner_name = input("Enter your name: ")
    item = {
        "name": item_name,
        "location": location,
        "date": date,
        "description": description,
        "person": owner_name
    }

    lost_items.append(item)

    print("\nLost item reported successfully!")

# Function to report a found item
def report_found_item():
    print("\n===== REPORT FOUND ITEM =====")

    item_name = input("Enter item name: ")
    location = input("Where did you find it? ")
    date = input("Enter date: ")
    description = input("Enter description: ")
    finder_name = input("Enter your name: ")

    item = {
        "name": item_name,
        "location": location,
        "date": date,
        "description": description,
        "person": finder_name
    }

    found_items.append(item)

    print("\nFound item reported successfully!")
# Function to search for an item

def search_item():
    print("\n===== SEARCH ITEM =====")

    search_name = input("Enter item name to search: ").lower()

    found = False

    print("\n--- Lost Items ---")

    for item in lost_items:
        if search_name in item["name"].lower():
            print("Item:", item["name"])
            print("Location:", item["location"])
            print("Date:", item["date"])
            print("Description:", item["description"])
            print("Owner:", item["person"])
            print("--------------------")
            found = True

    print("\n--- Found Items ---")

    for item in found_items:
        if search_name in item["name"].lower():
            print("Item:", item["name"])
            print("Location:", item["location"])
            print("Date:", item["date"])
            print("Description:", item["description"])
            print("Finder:", item["person"])
            print("-------------------")
            found = True

    if found == False:
        print("No matching item found.")

# Function to show all items

def show_all_items():
    print("\n===== ALL LOST ITEMS =====")

    if len(lost_items) == 0:
        print("No lost items reported.")
    else:
        for i, item in enumerate(lost_items, start=1):
            print("\nLost Item", i)
            print("Name:", item["name"])
            print("Location:", item["location"])
            print("Date:", item["date"])
            print("Description:", item["description"])
            print("Owner:", item["person"])

    print("\n===== ALL FOUND ITEMS =====")

    if len(found_items) == 0:
        print("No found items reported.")
    else:
        for i, item in enumerate(found_items, start=1):
            print("\nFound Item", i)
            print("Name:", item["name"])
            print("Location:", item["location"])
            print("Date:", item["date"])
            print("Description:", item["description"])
            print("Finder:", item["person"])


#     Function to remove an item

def remove_item():
    print("\n= REMOVE ITEM =")

    item_type = input("Enter type (lost/found): ").lower()
    item_name = input("Enter item name to remove: ").lower()

    if item_type == "lost":

        for item in lost_items:
            if item["name"].lower() == item_name:
                lost_items.remove(item)
                print("Lost item removed successfully!")
                return

        print("Item not found.")

    elif item_type == "found":

        for item in found_items:
            if item["name"].lower() == item_name:
                found_items.remove(item)
                print("Found item removed successfully!")
                return

        print("Item not found.")

    else:
        print("Invalid type.")

#   MAIN PROGRAM

while True:

    print("       LOST & FOUND SYSTEM")
    print("====================================")
    print("1. Report Lost Item")
    print("2. Report Found Item")
    print("3. Search Item")
    print("4. Show All Items")
    print("5. Remove Item")
    print("6. Exit")
    print("====================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        report_lost_item()

    elif choice == "2":
        report_found_item()

    elif choice == "3":
        search_item()

    elif choice == "4":
        show_all_items()

    elif choice == "5":
        remove_item()

    elif choice == "6":
        print("\nThank you for using Lost & Found System!")
        break

    else:
        print("\nInvalid choice! Please try again.")