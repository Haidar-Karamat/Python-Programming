month_list = ["January", "february", "March", "April", "May"] # month list
expense_list = [2340, 2500, 2100, 3100, 2980] # expense list
en_ex = input("Enter the Expenses:-")
en_ex = int(en_ex) # convert into int type
month = 0
for x in range(len(expense_list)):
    if en_ex == expense_list[x]:
        month = x
        break
if month >= 0:
    print(f"you spent {en_ex} in {month_list[month]}")
else:
    print(f"you don't spent {en_ex} in any month")

