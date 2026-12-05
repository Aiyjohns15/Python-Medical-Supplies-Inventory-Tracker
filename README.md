# Community Health Clinic Inventory Tracker

**A Python-based inventory management system that helps community health clinics track medical supplies, identify low-stock items, and catch errors in inventory transaction records.**

## Business scenario:

A community health clinic needs a reliable way to monitor its medical supplies and identify items that require restocking.Staff members currently rely on transaction logs to track inventory additions, removals, and searches.

The supply coordinator needs to know which supplies are running low within each category and whether any transaction records contain errors. Incorrect transactions could result in inaccurate inventory counts, making it difficult to determine whether essential medical supplies are available when needed.

The objective is to automate inventory updates, validate transaction records, and generate a low-stock report.

## What it does: 

The program reads and processes inventory transactions from healthcare_transactions.txt. 

**The script:**

   • Reads transaction records from a text file.

   • Validates transaction commands, required fields, quantities, and categories.

   • Processes valid ADD and REMOVE transactions and increments inventory quantities accordingly.
 
  • Processes SEARCH transactions to retrieve an item's current quantity.

   • Skips invalid transactions and prints explanations.

   • Maintains inventory using a dictionary of MedicalSupplies objects.

   • Identifies low-stock items using category-specific thresholds.

   • Displays a complete inventory summary and a separate low-stock report.

   • Exports the updated inventory to inventory.json.

## Findings: 

The program identifies malformed transaction records and reports them instead of allowing them to affect inventory counts.

### Transaction Validation Findings

During processing, the program encountered and skipped 5.12% lines in healthcare_transactions.txt .

• **Blank lines**: Empty records in the transaction file.

• **Insufficient stock**: Removal requests exceeding the available quantity.

• **Invalid transactions**: Records containing incorrect formatting or invalid information.

• **Items not found**: Search or removal requests referencing items that were not present in the inventory.


### Low-Stock Findings

The program identified two supplies that fell below their assigned category thresholds:

| Medical Supply        | Category   | Quantity Remaining | Minimum Threshold |
|-----------------------|------------|-------------------:|------------------:|
| Blood Pressure Cuffs  | Equipment  | 0                  | 10                |
| Elastic Bandages      | Wound Care | 1                  | 15                |

These findings alert staff that two supplies have fallen below their assigned category thresholds and need to be restocked.

## Key decisions:

### 1. Object-Oriented Programming

   I created a **MedicalSupplies** class to represent individual inventory items.

   Each object stores three attributes:

   • **name**: Identifies the medical supply.

   • **quantity**: Tracks the number of units available.

   • **category**: Identifies the supply's inventory classification.

   I also implemented an **is_low_stock()** method within the class so each object can determine whether its quantity falls below the minimum threshold for its category.

### 2. Category-Specific Thresholds

   I used a dictionary called CATEGORY_THRESHOLDS to assign different minimum stock levels to each supply category:

   | Category   | Minimum Threshold |
   |------------|------------------:|
   | Equipment  | 10                |
   | Medication | 20                |
   | PPE        | 20                |
   | Wound Care | 15                |

### 3. Dictionary-Based Inventory and Search

   I chose a dictionary to store inventory items, using each supply's name as its key and its MedicalSupplies object as its value. This allows the program to retrieve an item directly by name using the dictionary's .get() method.
    
   The search operation has an average-case time complexity of O(1), compared with O(n) for a linear search through a list. This approach is useful because the program performs repeated searches and inventory updates while processing the transaction file.

### 4.  Input Validation and Error Handling

I separated transaction validation from transaction processing.

   • **validate_line()** checks whether a transaction contains valid information.

   • **process_transactions()** applies valid transactions and checks whether they can be completed.

   • **try/except** blocks handle invalid integer conversions and prevent malformed quantities from crashing the program.

This separation helps ensure that incorrect transaction records do not silently affect inventory counts.


## How to run it:
 
### Requirements:

   •Python 3

  •The project files and transaction data file in their expected directory structure.

From the project root directory, run:

    python3 Analysis/inventory.py


## Reflection:

This project strengthened my understanding of Python fundamentals and how they can be applied to a practical business problem.

• I learned how classes and objects can organize related inventory information and methods, making the program easier to maintain.

• I learned the importance of validating input before processing it and using try/except to handle unexpected data without interrupting the entire program.

• I learned how dictionaries provide average-case O(1) lookups. I would improve the program by adding line-number tracking, error counters, and automated tests to make transaction auditing and reporting more detailed.


For additional insight, see `analysis/REFLECTION.md`.



