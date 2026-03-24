
#  Personal Expense Tracker

A desktop application to track your income and expenses with visual analytics. Built with Python, Tkinter, and Matplotlib.

---

## Screenshots

![alt text](image.png)
![alt text](image-3.png)
![alt text](image-2.png)

---

## Features

### Transaction Management
- Add income and expense transactions
- Dynamic categories (different for Income vs Expense)
- View all transactions in a sortable table
- Filter transactions by month and type
- Delete unwanted transactions

### Analytics & Reports
- Real-time balance display in header
- Monthly financial summary
- Pie chart - Expense distribution by category
- Bar chart - Monthly income vs expense comparison
- Export data to Excel or CSV

### User Interface
- Clean professional dark blue theme
- Three main tabs for easy navigation
- Responsive layout with scrollbars
- Mouse wheel support
- Success/error popup messages

---

##  Quick Start

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Installation

**Step 1:** Download or clone the files
```
expense_tracker.py
gui.py
requirements.txt
```

**Step 2:** Install required packages
```bash
pip install -r requirements.txt
```

**Step 3:** Run the application
```bash
python gui.py
```

---

##  Files in This Project

| File                  | Purpose                                                    |
|-----------------------|------------------------------------------------------------|
| `expense_tracker.py`  | Logic module - handles data, calculations, file operations |
| `gui.py`              | GUI module - creates the user interface                    |
| `requirements.txt`    | List of Python packages needed                             |
| `expenses.csv`        | Data storage file (auto-created when you add data)         |

---

## How to Use

### Adding a Transaction
1. Go to **"➕ ADD TRANSACTION"** tab
2. Enter date (YYYY-MM-DD) or use today's date
3. Select **Type**: Income or Expense
4. Choose **Category** (auto-updates based on type)
5. Enter **Amount** (positive number only)
6. Add **Description** (optional)
7. Click **"ADD TRANSACTION"**

### Viewing Transactions
1. Go to **"📋 VIEW TRANSACTIONS"** tab
2. Use filters to see specific months or types
3. Table updates automatically
4. Select a transaction and click **"DELETE SELECTED"** to remove it
5. Click **"EXPORT TO EXCEL"** to save all data

### Viewing Charts
1. Go to **"📊 SUMMARY & CHARTS"** tab
2. Select a month from dropdown
3. Click **"EXPENSE BY CATEGORY"** for pie chart
4. Click **"MONTHLY INCOME VS EXPENSE"** for bar chart

---

##  Data Storage

All data is stored in `expenses.csv` with these columns:

| Column      | Description          | Example        |
|-------------|----------------------|----------------|
| Date        | Transaction date     | 2024-01-15     |
| Type        | Income or Expense    | Income         |
| Category    | Transaction category | Salary         |
| Amount      | Transaction amount   | 5000.00        |
| Description | Optional notes       | Monthly salary |

You can open this file in Excel or any text editor.

---

##  Requirements

Create `requirements.txt` with:
```
pandas>=1.3.0
matplotlib>=3.4.0
openpyxl>=3.0.0
```

Install with:
```bash
pip install -r requirements.txt
```

---

##  Categories

### Income Categories
💰 Salary | 💼 Freelance | 📈 Investment | 🎁 Gift | 🏦 Interest | 💵 Bonus | 🏆 Prize | 💻 Online Work | 📊 Business | 💰 Other Income

### Expense Categories
🍔 Food & Dining | 🚗 Transport | 🛍️ Shopping | 🎬 Entertainment | 💡 Bills & Utilities | 🏠 Rent/Mortgage | 🏥 Healthcare | 📚 Education | ✈️ Travel | 💪 Fitness | 📱 Electronics | 🎁 Gifts | 💸 Other Expenses

*Categories change automatically when you switch between Income and Expense*

---

##  Troubleshooting

### Error: "No module named pandas"
```bash
pip install pandas
```

### Error: "No module named matplotlib"
```bash
pip install matplotlib
```

### Error: "No module named openpyxl"
```bash
pip install openpyxl
```

### Charts not showing
- Add at least one expense transaction first
- Select a month that has data
- Check console for error messages

### CSV file corrupted
- Delete `expenses.csv` file
- Restart application (it creates a new file)

---

##  How It Works

### Data Flow
1. User enters data in GUI
2. GUI validates input
3. GUI calls logic methods
4. Logic saves to CSV file
5. GUI refreshes display

### Key Features Explained

**Dynamic Categories:** When you select Income, the category dropdown shows income-related options. When you select Expense, it shows expense-related options.

**Real-time Updates:** Header shows balance, income, and expense totals that update instantly when you add or delete transactions.

**Filters:** Use month and type filters to quickly find specific transactions. Table updates automatically.

**Charts:** Pie chart shows expense breakdown by category. Bar chart compares income vs expense for each month.

---

##  Tips

- Use **Clear Form** button to reset the add form
- Select **All** in month filter to see all transactions
- Export regularly to backup your data
- Add descriptions to remember transaction details

---

##  Future Enhancements

- Add budget limits for categories
- Add recurring transactions
- Add receipt image upload
- Add multiple currency support
- Add dark/light theme toggle
- Add password protection
- Add cloud backup option

---

##  Contributing

This project was created as an internship project. Suggestions welcome!

---

##  License

Created as part of internship at **Syntecxhub**

---

##  Author
 Zahra Bilal
 Intern at Syntecxhub

---

