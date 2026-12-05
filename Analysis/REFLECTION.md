# Written Reflection

## Assumptions (Question, Assumption, Risk)


1. Assumption 1
   - **Question:** What quantity should qualify as low stock for each medical supply category? Should there be different thresholds per category?
   - **Assumption:** I established my own threshold for each category.
   - **Risk:** If my thresholds are too high or low, the tracker could incorrectly flag supplies as low stock or fail to identitfy items that need restocking. This could lead to shortages or unnecessary supply orders.
2. Assumption 2
   - **Question:** What should happen when a transaction contains missing, incorrect, or unexpected information?
   - **Assumption:** I assumed that invalid transactions should be skipped rather than processed because changing inventory based on incorrect information could produce inaccurate supply counts.
   - **Risk:** If invalid transactions are not identified and reported, the clinic could have incorrect inventory records and make restocking decisions based on unreliable information.

## The 3+ edge cases you found and handled


1. Line 147: ADD,Saline Solution 500mL,five,Medication - NONNUMERIC QUANTITY

 - What was wrong: The quantity was entered as the word five instead of a number.
  - What my code does: The try/except ValueError block catches the conversion error when Python attempts to convert the quantity to an integer.
   - Result: Skips the line because the quantity cannot be converted into a valid integer.
   
   
2. Line 358: ADD,Elastic Bandages,7,Wound Care,extra,fields — EXTRA FIELDS

 - What was wrong: The transaction contains more fields than the ADD command requires.
  - What my code does: The len(parts) != 4 condition checks that an ADD transaction contains exactly four fields.
   - Result: Skips the line because the transaction has an incorrect number of fields.
   
   
3. Line 374: REMOVE,Acetaminophen 500mg — MISSING QUANTITY

  - What was wrong: The REMOVE transaction is missing the quantity field.
   - What my code does: The len(parts) != 3 condition checks that a REMOVE transaction contains exactly three fields.
   - Result: Skips the line because the required quantity is missing.
  
   
## Function scope

Python uses scope to determine where variables can be accessed. Variables created inside a function are called local variables, meaning they are only accessible within that function. Even if a local variable has the same name as a variable outside the function, Python treats them as separate variables.

If every variable were visible everywhere, functions could accidentally overwrite each other's variables, leading to unexpected results, naming conflicts, and harder-to-debug code.

## Search complexity: linear scan vs. dict lookup

 My inventory is stored in a dictionary (dict), where each item's name is used as the key and its MedicalSupplies object is stored as the value. This allows me to organize and retrieve inventory items by name without searching through an entire list.

 My find_item() function uses the dictionary's .get() method to look up an item. This gives the function an average time complexity of O(1).

If my inventory grows from approximately 25 items to 10,000 items, find_item() will still retrieve an item by name in approximately constant time on average. This is because a dictionary uses its keys to locate values efficiently.

## AI-assisted edge-case discovery

I would prompt an AI assistant with:

"Review my community health clinic inventory tracker and identify additional types of invalid or unexpected input that I may have overlooked.  What could go wrong with each example and suggest how I could handle it in my code."

Before trusting it i would compare the AI's suggested edges agaist my actual file to make sure that they are realistic.

## One real AI prompt, checked


```text
"Review my process_transactions() function for my community health clinic inventory tracker. Am I initializing my error_counts in the correct place? Is my error_counts print statment in a good spot?"
```

- **Technique:** 
•Task: Asked the AI to help implement an error counter.

   •Context: Identified the specific function, process_transactions(), and explained its purpose.

    •Output: Requested an explanation of where to initialize, increment, and print the counter.

- **What came back:** The AI recommended initializing error_counts = 0 before the loop, using error_counts += 1 whenever a transaction is skipped, and printing the final count outside the loop.
- **How I checked it:** I reviewed the placement of the print statement and ran my program using the actual healthcare_transactions.txt file to see whether the final count appeared after all transactions had been processed.
- **What the check showed:** Initializing the counter before the loop allowed it to accumulate errors, incrementing it inside the loop counted each skipped transaction, and printing it after the loop displayed the final total instead of printing a running count after every transaction.
