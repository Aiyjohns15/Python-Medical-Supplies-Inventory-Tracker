"""
Command-line inventory tracker -- you choose the scenario.

See ../PROJECT_OVERVIEW.md to pick your stakeholder and data file. Design your own
class for one inventory item, based on what *your* stakeholder needs.
There's no single right set of attributes, and that's on purpose.

Run it from your repo's top folder (not from inside this folder):
    python3 starter/inventory.py
Before your final push you'll rename this folder to analysis/.
"""
import json
CATEGORY_THRESHOLDS = {"Equipment" : 10,
    "Medication" : 20,
    "PPE" : 20,
    "Wound Care" : 15
}
Categories = ["Equipment", "Medication", "PPE", "Wound Care"]
class MedicalSupplies:

    """
    def __init__(self,name,quantity, category):
        self.name = name
        self.quantity = quantity
        self.category = category
    TODO: rename this class to something that fits your scenario, and
    write a real docstring. What does one of these represent? At minimum
    you'll need a name and a quantity. Add what your stakeholder asked
    for, not more and not less."""

    def __init__(self,name,quantity, category):
        self.name = name
        self.quantity = quantity
        self.category = category

    def is_low_stock(self):
        """Checks wether the supply quantity is at or below
        the minimum threshold assigned to it's category"""
        # TODO: return True or False. Your stakeholder didn't say what
        # "low" means, so decide, and write down the assumption in
        # REFLECTION.md's "Assumptions" section.
        if self.category == "Equipment":
            return self.quatntity <= CATEGORY_THRESHOLDS["Equipment"]
        elif self.category == "Medication":
                    return self.quatntity <= CATEGORY_THRESHOLDS["Medication"]
        elif self.category == "PPE":
                    return self.quatntity <= CATEGORY_THRESHOLDS["PPE"]
        elif self.category == "Wound Care":
                    return self.quatntity <= CATEGORY_THRESHOLDS["Wound Care"]
        else:  return False


def read_batch_file(filepath):
    """
    Read the batch file at `filepath` and return a list of its lines
    (strings), unchanged. Deciding whether a line is usable happens in
    validate_line(), not here. Use this docstring as the model for the
    ones you write below: what the function does, what it takes, and what
    it returns.
    """
    # TODO: implement
    with open("healthcare_transactions.txt", "r") as file:
        lines = file.readlines()
    return lines


def validate_line(line):
    # TODO: implement. One choice worth making on purpose: a quantity can
    # be present but not a number ("five"). Wrap int(quantity) in a
    # try/except ValueError. That asks Python "did this work?" instead
    # of trying to predict every way it could fail.
    """
    Check wether a transaction line has the correct number of fields
    and valid information. Return the parsed transaction if valid,
    or None if invalid.
    """
    parts = line.strip().split(",")
    if not parts: 
        return None 
    
    command = parts[0].upper()
    name = parts[1].strip()

    #Validate "ADD" transactions
    if command == "ADD":
        quantity = parts[2].strip()
        category = parts[3].strip()
        if len(parts) != 4:
            return None
        try:
            quantity = int(parts[2])
        except ValueError:
            return None
        if quantity <= 0:
            return None
        return (command, name, quantity, category)
    #Validate "REMOVE" transactions
    if command == "REMOVE":
        
        if len(parts) != 3:
            return None
        try:
            quantity = int(parts[2])
        except ValueError:
            return None
        try:
            quantity = int(parts[2].strip())
        except: IndexError
        if quantity <= 0:
            return None
        return (command, name, quantity,)
    #Validate "SEARCH" transaction
    if command == "SEARCH":
            if len(parts) != 2:
                return None
            return (command, name,)
    
def process_transactions(lines):
    """
    Processes validated transactions and updates the inventory.
    Takes a list of transaction lines and returns an inventory
    dictionary containing medical supply objects.
    """
    # TODO: implement. Loop over the lines, apply each valid one to your
    # collection of items, and print a specific message for each line
    # you skip. Return the collection at the end. The full inventory
    # printout is print_summary's job, not this function's.
    inventory = {}

    for line in lines:
        if not line.strip(): #Skips blank line and explains why
            print(f"Line skipped: Blank Line.")
            continue

        transaction = validate_line(line) #Skips invalid line and explains why
        if transaction is None:
            print(f"Line skipped: Invalid Transaction.")
            continue
        command = transaction[0]
        name = transaction[1]
        
        if command == "ADD":
            quantity = transaction[2]
            category = transaction[3]
            if name not in inventory:
                inventory[name] = MedicalSupplies(name, 0, category)
            if inventory[name].category != category:
                print(f"Line skipped: Category mismatch.")
                continue
            inventory[name].quantity += quantity

        elif command == "REMOVE":
            quantity = transaction[2]
            if name not in inventory:
                print(f"Line skipped: Item not found.")
                continue
            if inventory[name].quantity < quantity:
                print(f"Line skipped: Insufficient stock.")
                continue

            inventory[name].quantity -= quantity
        # Process SEARCH
        elif command == "SEARCH":
            if name in inventory:
                print(f"{name}: {inventory[name].quantity} units")
            else:
                print(f"{name}: Item not found.")

    return inventory

def find_item(items, name):
    """
    Searches the inventory for an item by name.
    Takes an inventory dictionary and an item name.
    Returns the matching MedicalSupplies object or None if not found.
    """
    # TODO: implement
    return items.get(name)


def export_to_json(items, filepath="inventory.json"):
    """TODO: write your own docstring. json.dump can't write your objects
    directly, so turn each one into a dict first."""
    # TODO: implement
    pass


def print_summary(items):
    """TODO: write your own docstring."""
    # TODO: implement. This one only prints, so it doesn't need to return
    # anything.
    pass


# TODO: point this at the data file for the scenario you chose.
lines = read_batch_file("data/____________.txt")
items = process_transactions(lines)
print_summary(items)
export_to_json(items)
