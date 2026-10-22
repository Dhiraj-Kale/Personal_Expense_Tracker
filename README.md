💰 Personal Expense Tracker

A web-based personal finance management application built using Python, Django, and MongoDB. It helps users track income and expenses, manage monthly budgets, categorize transactions, and analyze their spending habits through interactive charts and reports.

📌 Project Overview

The Personal Expense Tracker is a college mini-project designed to simplify personal financial management. It provides a centralized platform where users can record their financial transactions, monitor their available balance, set monthly spending limits, and understand their financial activities.

The application aims to promote responsible spending habits through a simple, user-friendly, and secure interface.

🎯 Project Objectives

- Develop a simple and user-friendly expense tracking application.
- Record and manage income and expenses digitally.
- Organize transactions into meaningful categories.
- Calculate total income, expenses, balance, and monthly savings.
- Set monthly budgets and monitor spending limits.
- Generate visual reports and charts to analyze spending patterns.
- Protect users' financial data through authentication and access control.

✨ Key Features

🔐 User Authentication

- User registration and login.
- Secure password hashing.
- Logout and session management.
- Private financial records for individual users.

📊 Dashboard

- Total income overview.
- Total expenses overview.
- Available balance calculation.
- Current-month financial summary.
- Recent transaction history.
- Monthly budget progress.

💸 Transaction Management

- Add income and expense transactions.
- View, edit, and delete transactions.
- Record transaction amount, date, category, and description.
- Filter transactions by date and transaction type.

🗂️ Category Management

- Organize transactions into categories.
- Support for default and user-defined categories.
- Expense categories such as food, transportation, education, shopping, entertainment, and accommodation.
- Income categories such as salary, business income, and other income.

🎯 Budget Management

- Set monthly spending limits.
- Track expenses against the monthly budget.
- Calculate the remaining budget.
- Display warnings when spending limits are reached or exceeded.

📈 Reports and Analytics

- Monthly income and expense summaries.
- Category-wise expense charts.
- Daily spending trends.
- Monthly savings calculations.
- Interactive data visualization using Chart.js.

🛠️ Technologies Used

Technology| Purpose
Python| Main programming language
Django| Backend web framework
MongoDB| Database
PyMongo| MongoDB integration with Python
HTML5| Web page structure
CSS3| Styling and layout
Bootstrap 5| Responsive user interface
JavaScript| Client-side interactions
Chart.js| Charts and data visualization
Visual Studio Code| Development environment
MongoDB Compass| Database inspection and management

🏗️ Application Modules

The application is organized into the following modules:

1. Accounts Module — Registration, login, logout, and session management.
2. Dashboard Module — Financial summaries, available balance, and recent transactions.
3. Transaction Module — Creation, viewing, editing, deletion, and filtering of transactions.
4. Category Module — Management of income and expense categories.
5. Budget Module — Monthly budgets, budget tracking, and spending alerts.
6. Reports Module — Financial summaries, spending trends, and graphical reports.
7. Core Module — Shared configuration, database connectivity, and utility functions.

🗄️ Database Design

MongoDB is used as the primary database for storing application data.

Collection| Description
"users"| User account information and password hashes
"categories"| Default and user-defined transaction categories
"transactions"| Income and expense records
"budgets"| Monthly spending limits
"sessions"| Session data, if database-backed sessions are configured
- Transaction ID
- User ID
- Transaction type (income or expense)
- Amount
- Category
- Transaction date
- Description

Budget Data

Each budget contains relevant information such as:

- Budget ID
- User ID
- Month and year
- Spending limit

Data security: Each transaction and budget is associated with its respective user account. 
The application must enforce user-level access controls to prevent unauthorized access to private financial records.

⚙️ System Requirements

Software Requirements

- Python 3
- Django
- MongoDB Server or MongoDB Atlas
- PyMongo
- pip package manager
- Visual Studio Code or another code editor
- A modern web browser

Hardware Requirements

- Computer or laptop capable of running Python and the development environment.
- Minimum 4 GB RAM recommended.
- Sufficient disk space for project dependencies and database storage.
- Internet connection if using MongoDB Atlas.

🚀 Installation and Setup

Follow these steps to run the project locally.

1. Clone the Repository

git clone https://github.com/YOUR_USERNAME/personal-expense-tracker.git

Navigate to the project directory:

cd personal-expense-tracker

2. Create a Virtual Environment

python -m venv venv

Activate the virtual environment.

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

3. Install Dependencies

If the project contains a "requirements.txt" file, run:

pip install -r requirements.txt

Otherwise, install the initial dependencies:

pip install django pymongo

Additional packages may be required depending on the final implementation.

4. Configure MongoDB

Start your local MongoDB server or create a MongoDB Atlas database.

Configure the MongoDB connection string using environment variables or the project's configuration settings.

Example environment variable:

MONGODB_URI=mongodb://localhost:27017/
MONGODB_NAME=personal_expense_tracker

Do not commit database credentials, secret keys, or other sensitive configuration values to GitHub.

Note: Django does not use PyMongo as its default database backend. This project must configure MongoDB integration explicitly, using PyMongo for database operations or a compatible integration where appropriate.

5. Run the Application

After configuring the database and completing the project's Django settings, run:

python manage.py runserver

Open the following address in your browser:

http://127.0.0.1:8000/

Note: The exact setup steps may vary depending on the project's implementation and database integration.

🔄 Application Workflow

1. The user registers for an account or logs in.
2. The application authenticates the user.
3. The user accesses the dashboard.
4. Income and expense transactions are added and categorized.
5. Transaction data is validated and stored in MongoDB.
6. The dashboard calculates income, expenses, balance, and budget usage.
7. The user views financial summaries and spending charts.
8. The user manages monthly budgets and reviews spending patterns.

📁 Suggested Project Structure

The following is a suggested directory structure. It can be adjusted to match the actual implementation.

personal-expense-tracker/
│
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── config/
│   ├── init.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── accounts/
│   ├── views.py
│   ├── urls.py
│   └── templates/
│
├── transactions/
│   ├── views.py
│   ├── urls.py
│   └── templates/
│
├── budgets/
│   ├── views.py
│   ├── urls.py
│   └── templates/
│
├── reports/
│   ├── views.py
│   └── urls.py
│
├── core/
│   └── database.py
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   └── registration/
│
└── static/
    ├── css/
    ├── js/
    └── images/

🔒 Security Considerations

- Use secure password hashing for account credentials.
- - Keep Django secret keys and database credentials out of source control.
- Validate user input on the server side.
- Enforce authentication and authorization for private pages.
- Restrict database queries to the authenticated user's records.
- Use Django's CSRF protection for applicable forms.
- Use HTTPS and secure cookie settings when deploying the application.

📌 Project Status

- Project Title: Personal Expense Tracker
- Project Type: College Mini-Project
- Domain: Web Application / Personal Finance Management
- Backend: Python and Django
- Database: MongoDB
- Database Integration: PyMongo
- Frontend: HTML5, CSS3, Bootstrap 5, and JavaScript
- Visualization: Chart.js
- Current Stage: Design and Planning

🔮 Future Enhancements

- Export financial reports to CSV and PDF.
- Introduce individual budgets for expense categories.
- Add personal savings goals.
- Compare spending across multiple months.
- Implement advanced transaction search and filtering.
- Add recurring transactions and reminders.
- Deploy the application to a secure cloud environment.
- Improve analytics with additional financial insights.

🎓 Learning Outcomes

This project demonstrates practical implementation of:

- Python web application development.
- Django routing, views, templates, and authentication.
- MongoDB database integration using PyMongo.
- CRUD (Create, Read, Update, Delete) operations.
- User-level access control and data validation.
- Responsive web design using Bootstrap.
- Data visualization using Chart.js.
- Personal finance tracking and budget management.

🤝 Contributing

Contributions and suggestions are welcome.

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push your branch to GitHub.
5. Open a pull request.

📄 License

This project can be distributed under the MIT License. Add a "LICENSE" file to the repository if you choose to use that license.

👨‍💻 Author

Your Name

- GitHub: "YOUR_USERNAME" (https://github.com/YOUR_USERNAME)

---

⭐ If you find this project useful, consider giving the repository a star!

Personal Expense Tracker — Track your money, manage your budget, and build better financial habits.

Transaction Data

Each transaction contains relevant information such as:
