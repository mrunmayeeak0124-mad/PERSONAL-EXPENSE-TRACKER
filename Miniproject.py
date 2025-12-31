expenses=[]
budget=0.0
while True:
  print("="*40)
  print("PERSONAL EXPENSE TRACKER".center(40))
  print("="*40)
  print('1.ADD NEW EXPENSE')
  print('2.VIEW ALL EXPENSE')
  print('3.CATEGORY SUMMARY')
  print('4.SET/CHECK BUDGET')
  print('5.SEARCH EXPENSE')
  print('6.EXIT')
  print("="*40)
  choice = int(input("Enter your choice(1-6): "))
  if(choice==1):
      print("--- ADD NEW EXPENSE ---")
      categories = ["Food", "Transport", "Entertainment", "Shopping", "Bills", "Others"]
      temp = ",".join(categories)
      print(f'Available categories: {temp} ')
      category = input("Enter category of Item: ").title()
      if category in categories:
        pass
      else:
        print("This category will be considered in others.")
        category= "Others"
      amount = float(input("Enter amount: "))
      desc = input("Enter description: ")
      expense = {}
      expense["Category"] = category
      expense["Amount"] = amount
      expense["Desc"] = desc
      #expense={"Category":category, "Amount":amount, "Desc":desc}
      print(expense)
      expenses.append(expense)
      #print(expenses)
      print("\n✓ Expense added successfully!")

  elif(choice==2):
      print("---VIEW  ALL EXPENSES---")
      print("Your expenses are as below: ")
      count=1
      total=0
      for i in expenses:
        print(f"#{count} | {i['Category']} | {i['Amount']} | {i['Desc']}")
        count = count + 1
        total = total + i['Amount']
      print("-"*25)
      print(f"You spent total of ₹ {total}")
      print(f"Total count of categories: {count - 1} ")

  elif(choice==3):
        summary_cat={}
        categories_sum=0
        for i in categories:
            summary_cat[i]=0
        for i in expenses:
           item=i['Category']
           amount=i['Amount']
           summary_cat[item]=summary_cat[item]+amount
        print("---CATEGORY SUMMARY---")
        for i,j in summary_cat.items():
          if j != 0:
           print(f"{i} : ₹{j}")
           categories_sum = categories_sum+ j
        print("-"*25)
        print(f"Total spent on all categories: ₹{categories_sum}")

  elif(choice==4):
      print("---SET/CHECK BUDGET---")
      if budget !=0:
          pass
      else:
          budget=float(input("Enter The budget you want to set::"))
          print(f"Currently Monthly Budget : {budget}")
      total_expense=0
      for i in expenses:
        total_expense = total_expense + i['Amount']
      print(f"Total expense so far : {total_expense}")
      # print(f"Remaining Budget : {budget} - {categories_sum}")
      # status= {budget} - {categories_sum}
      if budget > total_expense:
        print(f"Status:Within bugdet. Keep it up👍. You still have the budget of {budget-total_expense} to spend.")
      else:
        print(f"Status:Oops, Insufficient Budget by {total_expense-budget}.")

  elif(choice==5):
      print("---SEARCH EXPENSE---")
      choice= input("Enter the type you want to search (category,amount,desc)::")
      if choice == "category":
        select_cat=input("Enter the category for search::")
        for i in expenses:
          if i['Category'].title() == select_cat:
            print(i["Category"], i["Amount"], i["Desc"])
      if choice == "desc":
        select_cat=input("Enter the desc for search::")
        for i in expenses:
          if i["Desc"] == select_cat:
             print(i["Category"], i["Amount"], i["Desc"])
      if choice == "amount":
        select_cat =float(input("Enter the amount for search::"))
        for i in expenses:
          if i["Amount"] == float(select_cat):
            print(i["Category"], i["Amount"], i["Desc"])
  elif(choice==6):
      print("---THANK YOU FOR VISITING!!---")
      break
  else:
    print("\nInvalid option, Please try again.")