# EJARKAMINOR OTHNIEL BU24CSC1187
status = int(input("Enter filing status (0=Single, 1=Married Joint or Qualified Widow(er), 2=Married Separate, 3=Head of Household): "))
income = float(input("Enter taxable income: "))

brackets = [(8350, 0.10), (33950, 0.15), (82250, 0.25), (171550, 0.28), (372950, 0.33), (float('inf'), 0.35)]

tax = 0
previous_limit = 0

for limit, rate in brackets:
    if income > previous_limit:
        taxable_amount = min(income - previous_limit, limit - previous_limit)
        tax += taxable_amount * rate
        previous_limit = limit
    else:
        break

print("Total tax is:", round(tax, 2))
