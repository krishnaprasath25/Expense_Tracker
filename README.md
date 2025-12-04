# 💰 Expense Tracker

A full-stack web application built with **Django** (backend) and **HTML/CSS/JS** (frontend) to manage and track personal finances. Users can add income/expenses, manage categories, visualize analytics, and keep track of their balance.

---

## Project Structure

`Expense Tracker/` contains the following:

* `miniproject/`: Django project folder

  * `expense_tracker/`: Django app with `views.py`
  * `miniproject/`: Django settings folder (`settings.py`)
* `expense_tracker_html/`: HTML pages for frontend
* `requirements.txt`: Python dependencies
* `.gitignore`: Files/folders to ignore in Git
* `screen_shots/`: Folder to store screenshots
* `venv/`: Virtual environment (ignored in Git)

---

## Features

**Frontend (HTML/CSS/JS):**

* User login and account creation
* Add new transactions:

  * Select transaction type: Expense or Income
  * Choose category (or add new category dynamically)
  * Select date and add notes
* Update or delete existing transactions
* Filter transactions by date range and type
* Dashboard shows Income, Expense, and Balance
* Analytics page:

  * Visualize transactions with charts
  * Select date range, transaction type, and chart type

**Backend (Django):**

* API endpoints for transactions, categories, and analytics
* Handles user authentication and account management
* Supports adding new categories dynamically based on transaction type

---

## Setup Instructions

**Backend (Django):**

1. Clone the repository:

```bash
git clone <your-repo-url>
cd "Expense Tracker"
```

2. Activate virtual environment:

* Windows: `.env\Scripts\activate`
* Mac/Linux: `source venv/bin/activate`

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run Django server:

```bash
cd miniproject
python manage.py runserver
```

Backend runs at `http://127.0.0.1:8000/`

**Frontend (HTML/CSS/JS):**

1. Open the HTML pages located in `expense_tracker_html/` directly in your browser.

*The pages interact with the Django backend running on `127.0.0.1:8000`.*

---

## Screenshots


**Home Screen:**
![Home Screen](screen_shots/dashboard.png)

**Add Transaction:**
![Add Transaction](screen_shots/add_transactions.png)

**Expense Table:**
![Transaction Table](screen_shots/landing_page.png)


**Add category:**
![Add Category](screen_shots/add_category.png)

**Analytics Page:**
![Line chart](screen_shots/linechart.png)
![Bar chart](screen_shots/barchart.png)


**Login Page:**
![Home Screen](screen_shots/login_page.png)

*(Add more screenshots in the `screen_shots/` folder and link them here as needed.)*

---

## Notes

* Activate the virtual environment before running the Django server.

---

## Author

Krishna

---
