# Project: Loan Approval Management System
Customer_Name=input("Enter Your Name:")
Customer_ID=int(input("Enter Your Customer ID:"))
Customer_Age=int(input("Enter Your Age:"))
Monthly_Salary=int(input("Enter Your Salary:"))
Credit_Score=int(input("Enter Your Credit Score:"))
Loan_Amount_Required=int(input("Enter Your Required Loan Amount:"))
Account_Balance=50000
print("Customer Name:", Customer_Name)
print("Customer ID:", Customer_ID)
print("Customer Age:", Customer_Age)
print("Monthly Salary:", Monthly_Salary)
print("Credit Score:", Credit_Score)
print("Loan Amount Required:", Loan_Amount_Required)
print("Account Balance:", Account_Balance)


# Using Arithemetic Operator
Annual_Salary=Monthly_Salary*12
print("Annual Salary:", Annual_Salary)

# Using Unit Digit to identify last digit of customer ID
Unit_Digit=(Customer_ID %10)
print("Unit Digit:", Unit_Digit)

# Using Indexing In Customer Name
Indexing=Customer_Name[0]
print("Indexing:", Indexing)

# String Replication
String_Replication=Customer_Name*3
print("String Replication:", String_Replication)

# String Concatenation
Customer_Initial="D"
print(Customer_Name + Customer_Initial) 

# Using Memebership Operator to identify the Specific Character
print("R" in Customer_Name)

# Using Relational Operator to check the Condition satisfied or not
A=Credit_Score
B=790
print(A>=B)

# Using Logical operator to combine the sentence
Statement_1=Monthly_Salary>=30000
Statement_2=Account_Balance>=60000
print(Statement_1 and Statement_2)

# Using Augmented, Assignment operator to update account Balance
Account_Balance +=20000
print("Account Balance:", Account_Balance)

# Using Bitwise Operator
A=Account_Balance
B=Loan_Amount_Required
print(A & B)
print(A|B)
print(A^B)

# Dynamic Typing
Age_Text="Twenty Five"
print("Age_Text:", Age_Text)

# Output Display
print("Customer_Name:", Customer_Name,)
print(Customer_ID)

# Swapping Two Variables
A=Customer_Age
B=Credit_Score
A,B=B,A
print("A,B:", A,B)

# Conditional Statement->> Loan Approve Status
# Condition 1= Monthly Income is greater than 30000
# Condition 2= Age is greater than 22

if Monthly_Salary>30000 and Customer_Age>=22:
    print("Loan Approved")
elif Customer_Age<22:
    print("Not Eligible for Loan")
else:
    print("Loan Application Declined")

# Nested If Statement->> Loan Approve Status
# Condition 1= Monthly Income is greater than 30000
# Condition 2= Age is greater than 22
# Condition 3= Credit Score grater then 800

if Monthly_Salary>=30000:
    if Customer_Age>=22:
        if Credit_Score>=800:
            print("Loan Approved")
        else:
            print("Improve Your Credit Score")
    else:
        print("Not Eligible for Loan")
else:
    print("Increase Your Salary")
