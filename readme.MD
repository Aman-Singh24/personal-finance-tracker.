### Personal Finance Tracker

Project Description 
 
    This project is a web-based application that helps users manage their personal 
    finances in a simple and organized way. It includes secure user registration 
    and login, allowing each user to safely access their own data. Users can record 
    their income by specifying where the money was earned from and track their 
    daily expenses with categories and dates.

## Tools and Technologies used. 
 
. HTML 
. CSS
. JavaScript
. Django
. Sqlite3 (DB)
. Vscode

1. User Registration and Login Page 

    .Users can create their own accounts by registering with basic details 
    and securely log in to the system.
    . If user already has account they can directly login by using the previous 
    username and password.
    . i have used the in-built database of the framework to store the data 
    Regarding the users.

2. Dashboard Page 
 
    .The dashboard provides a quick and clear summary of the user’s 
    financial status. It displays total income, total expenses, and the 
    remaining balance in one place for easy tracking.
    . Users can quickly perform key actions such as adding expenses, adding 
    income, setting budgets, and viewing see their transaction history. This 
    dashboard helps users monitor their finances at a glance and take 
    immediate actions to manage their money effectively.

3. Expense Management Module

    .This section of the project allows users to record and manage 
    their daily expenses in an organized manner. Users can add expenses
    by entering the amount, selecting a category, choosing a date, and 
    optionally adding a description.
    . All added expenses are displayed in a clear tabular format showing the 
    date, category, amount, and description, along with the total amount 
    spent. This helps users easily track spending history, review past 
    transactions, and understand where their money is being used.
 
4. Income Management Module 
 
    .This part of the project allows users to record their income by entering 
    the income source, amount, and date. Users can mark income as 
    recurring if it is received regularly.
    . All added income entries are displayed in a clear list, helping users 
    track where their money comes from and understand their total 
    earnings.

5. Budget Management Module

    . This part of the project allows users to set a monthly budget for 
    different expense categories. Users can enter the category, budget 
    amount, and select the month.
    . The system tracks spending for each category and displays the total 
    budget, amount spent, and the remaining budget percentage. This 
    helps users clearly see how much money is left and manage their 
    expenses within the planned budget.

6. Transaction History Module 
 
    .This feature allows users to easily view and find their expenses. Users 
    can search expenses by category and choose to see only today’s 
    expenses using a simple checkbox.
    . All expenses are displayed in a clear table with the date, category, and 
    amount, making it easy for anyone to review spending and track where 
    money is being used.

7. Navigation Bar (Extra Feature) 
 
    .An additional navigation bar is included to make the application easier 
    to use. It allows users to quickly move between different sections such 
    as the dashboard, income, expenses, graphs, and transaction history.
    . The Navbar also displays a welcome message and provides a logout 
    option, helping users navigate the application smoothly and manage 
    their account easily.

## Project Flow Structure 

    Start
    │
    ▼
    User Registration
    │
    ▼
    User Login
    │
    ▼
    Personal Dashboard
    │
    ├── View Financial Summary
    │ ├─ Total Income
    │ ├─ Total Expenses
    │ └─ Remaining Balance
    │
    ├── Add Income
    │ ├─ Enter income source
    │ ├─ Enter amount & date
    │ └─ Save income record
    │
    ├── Add Expenses
    │ ├─ Enter amount
    │ ├─ Select category
    │ ├─ Select date
    │ └─ Save expense record
    │
    ├── View Expenses
    │ ├─ Expense list (date, category, amount)
    │ ├─ Search by category
    │ └─ Filter today’s expenses
    │
    ├── Set Monthly Budget
    │ ├─ Select category
    │ ├─ Enter budget amount
    │ └─ Select month
    │
    ├── Budget Tracking
    │ ├─ Compare budget vs expenses
    │ └─ Show remaining budget (%)
    │
    ├── Graphs
    │ └─ Visual view of budget usage
    │
    ├── Transaction History
    │ └─ View all income & expense records
    │
    └── Logout
    │
    ▼
    End

## Outcome 

The Personal Finance Tracker successfully meets all the requirements 
given in the project specification except the Graphs. The application 
allows users to securely create an account and log in to manage their 
personal financial data independently.
For code and Review : https://git-hub.com/Aman-Singh24  


Auther : Aman Rajesh Singh