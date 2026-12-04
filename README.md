# 💰 Personal Expense Tracker

A web-based personal finance management application built with **Python,
Django, and MongoDB**. It helps users manage income and expenses,
organize transactions into categories, set monthly budgets, and review
spending through a dashboard and visual reports.

## 📌 Project Overview

Personal Expense Tracker is a college mini-project designed to make
everyday financial tracking easier. Users can create an account, record
income and expenses, review their transaction history, and monitor
monthly budgets.

The application uses Django for web routing, views, templates, and
authentication workflows, and MongoDB accessed through PyMongo for
storing application data.

## 🎯 Project Objectives

-   Provide a simple interface for recording personal finances.
-   Maintain digital records of income and expenses.
-   Organize transactions by category.
-   Display income, expenses, and available balance.
-   Allow users to create and monitor monthly budgets.
-   Present financial summaries and charts.
-   Keep each user's financial records separate through authentication
    and user-level filtering.

## ✨ Features

### 🔐 User Accounts

-   User registration and login.
-   Password hashing.
-   Logout and session management.
-   User-specific financial records.

### 📊 Dashboard

-   Current-month income and expense summaries.
-   Available balance overview.
-   Recent transaction history.
-   Monthly budget progress.

### 💸 Transaction Management

-   Add income and expense transactions.
-   View transaction history.
-   Edit and delete transactions.
-   Store amount, category, date, and description.
-   Keep records associated with the signed-in user.

### 🗂️ Categories

-   Separate income and expense categories.
-   Seed the default categories using a Django management command.
-   Default expense categories: Food, Transport, Shopping, Bills,
    Health, and Education.
-   Default income categories: Salary, Freelancing, Business, and Other
    Income.

### 🎯 Monthly Budgets

-   Create monthly spending budgets.
-   Track expenses against a budget.
-   View remaining budget information.

### 📈 Reports

-   Monthly income and expense summaries.
-   Category-based spending visualization.
-   Charts using Chart.js.

## 🛠️ Technologies Used

  Technology           Purpose
  -------------------- --------------------------------------------
  Python               Main programming language
  Django               Web framework
  MongoDB              Database
  PyMongo              MongoDB connection and database operations
  HTML5                Page structure
  CSS3                 Styling
  Bootstrap 5          Responsive interface
  JavaScript           Client-side interactions
  Chart.js             Data visualization
  Visual Studio Code   Development environment
  MongoDB Compass      Database inspection

## 🏗️ Application Modules

1.  **Accounts** --- registration, login, logout, and session
    management.
2.  **Core** --- shared utilities, database connection, and dashboard
    functionality.
3.  **Transactions** --- adding, viewing, editing, and deleting
    transactions.
4.  **Budgets** --- monthly budget creation and tracking.
5.  **Reports** --- monthly summaries and charts.

## 🗄️ Database Design

The application uses MongoDB. The main collections are:

  Collection       Description
  ---------------- ----------------------------------------------
  `users`          User account information and password hashes
  `categories`     Income and expense categories
  `transactions`   Income and expense records
  `budgets`        Monthly spending limits

Transactions and budgets are associated with a user. Application queries
should restrict records to the currently authenticated user.

The project uses signed-cookie sessions; it does not require a MongoDB
`sessions` collection for this session configuration.

## ⚙️ Requirements

-   Python 3
-   pip
-   MongoDB Community Server running locally, or a configured MongoDB
    deployment
-   A modern web browser
-   Visual Studio Code or another code editor (recommended)

## 🚀 Installation and Setup

### 1. Clone the repository

``` bash
git clone https://github.com/Dhiraj-Kale/Personal_Expense_Tracker.git
cd Personal_Expense_Tracker
```

If you downloaded the source-code ZIP instead, extract it and open the
folder containing `manage.py` in your terminal.

### 2. Create a virtual environment

``` bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

``` powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

``` bat
venv\Scripts\activate.bat
```

**Linux/macOS:**

``` bash
source venv/bin/activate
```

### 4. Install dependencies

``` bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a file named `.env` in the same directory as `manage.py`. Add:

``` env
SECRET_KEY=replace-with-a-long-random-secret
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
MONGO_URI=mongodb://localhost:27017
MONGO_DB_NAME=personal_expense_tracker
```

Keep `.env` private. Do not commit it to GitHub. The repository should
contain `.env.example` with placeholder values, not real credentials.

### 6. Start MongoDB

Make sure your local MongoDB service is running before starting the
Django application.

### 7. Create the default categories

``` bash
python manage.py seed_categories
```

This command creates or updates the application's default income and
expense categories.

### 8. Check the Django project

``` bash
python manage.py check
```

### 9. Start the development server

``` bash
python manage.py runserver
```

Open this address in your browser:

<http://127.0.0.1:8000/>

To stop the development server, press `Ctrl + C` in the terminal.

## 🔄 Application Workflow

1.  A user registers or logs in.
2.  The application creates an authenticated session.
3.  The user opens the dashboard.
4.  The user records income or expenses and selects a category.
5.  Transaction data is stored in MongoDB.
6.  The dashboard displays financial summaries and recent transactions.
7.  The user can create monthly budgets.
8.  The user reviews reports and charts.

## 📁 Project Structure

The main folders and files are organized approximately as follows.
Individual files may vary as the project develops.

``` text
Personal_Expense_Tracker/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/
├── transactions/
├── budgets/
├── reports/
├── core/
│   ├── db.py
│   └── management/
│       └── commands/
│           └── seed_categories.py
├── templates/
└── static/
```

## 🔒 Security Notes

-   Passwords must be stored using secure password hashing, never as
    plain text.
-   Keep the Django secret key and database credentials out of source
    control.
-   Validate user input on the server side.
-   Require authentication for private financial pages.
-   Filter database operations by the authenticated user's ID.
-   Use CSRF protection for applicable forms.
-   This project is intended for learning and local development. Before
    public deployment, configure HTTPS, secure cookies, production
    settings, backups, rate limiting, and conduct a security review.

## 📌 Project Information

-   **Project Title:** Personal Expense Tracker
-   **Project Type:** College Mini-Project
-   **Domain:** Personal Finance Management
-   **Backend:** Python and Django
-   **Database:** MongoDB
-   **Database Integration:** PyMongo
-   **Frontend:** HTML, CSS, Bootstrap, and JavaScript
-   **Charts:** Chart.js
-   **Author:** Dhiraj Kale
-   **GitHub:** <https://github.com/Dhiraj-Kale/>

## 🔮 Future Enhancements

-   Export reports to CSV and PDF.
-   Add category-specific budgets.
-   Add savings goals.
-   Compare spending across multiple months.
-   Add recurring transactions and reminders.
-   Improve transaction search and filtering.
-   Deploy the application to a secure cloud environment.

## 🎓 Learning Outcomes

This project provides practical experience with:

-   Python and Django web application development.
-   Django URLs, views, templates, and authentication workflows.
-   MongoDB integration using PyMongo.
-   CRUD operations.
-   User-level access control and validation.
-   Responsive interfaces using Bootstrap.
-   Data visualization using Chart.js.

## 🤝 Contributing

Suggestions and improvements are welcome.

1.  Fork the repository.
2.  Create a feature branch.
3.  Make and test your changes.
4.  Commit and push your branch.
5.  Open a pull request.

## 📄 License

No license has been specified yet. If you want others to reuse, modify,
or distribute this project, choose an appropriate license and add its
license text in a `LICENSE` file.

------------------------------------------------------------------------

⭐ **Personal Expense Tracker --- Track your money, manage your budget,
and build better financial habits.**
