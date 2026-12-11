# ====================================================================
# Python Programming | Week 1 | Assignment: Tip calculator
# ====================================================================
# HOW TO USE THIS FILE
# 1. Read the task, then read the code from top to bottom.
# 2. Replace every ____ with your own code (or words, inside comments).
# 3. Run the file. Fix errors one at a time: read the message, find the line.
# 4. Test easy cases AND awkward cases before you say it works.
#
# SUBMIT IN TWO PARTS: (1) your pseudocode, then (2) your working code.
# Choose this OR the unit converter.
# ====================================================================

# ---- 1. UNDERSTAND: write one example by hand -------------------------------
# bill = 5000 naira, tip = 10 percent, 2 people
# tip = 5000 x 10 / 100 = 500   total = 5000 + 500 = 5500   each person pays = 5500 / 2 = 2750

# ---- 3. PLAN: pseudocode (submit this part FIRST) ----------------------------
# 1. Ask for the bill amount
# 2. Ask for the tip percentage
# 3. Ask for the number of people
# 4. tip = bill x percentage / 100
# 5. total = bill + tip
# 6. each = total / number of people
# 7. Show the tip, the total and what each person pays

# ---- 4. IMPLEMENT ---------------------------------------------------------------
bill = float(input("Bill amount: "))
tip_percent = float(input("Tip percentage (for example 10): "))
people = int(input("Number of people: "))

tip = bill * tip_percent / 100
total = bill + tip
each = total / people

print(f"Tip: {round(tip, 2)}")
print(f"Total: {round(total, 2)}")
print(f"Each person pays: {round(each, 2)}")

# Comment on the tip size
if tip_percent < 5:
    print("That is a small tip.")
elif tip_percent <= 15:
    print("That is a normal tip.")
else:
    print("That is a generous tip!")

# ---- 5. TEST AND TRACE: try these and write what you get ------------------------
# bill 5000, tip 10, people 2 -> each pays 2750.0
# bill 0, tip 10, people 1 -> total 0.0
# bill 5000, tip 10, people 0 -> what happens? The program crashes with
#   "ZeroDivisionError: division by zero" on the line each = total / people,
#   because you cannot divide by zero. (It still needs a check for people <= 0.)
