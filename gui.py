"""
Expense Tracker - GUI Module
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib
matplotlib.use('TkAgg')
from expense_tracker import ExpenseTrackerLogic

# Configure matplotlib style for clean look
plt.style.use('default')
plt.rcParams['font.family'] = 'Segoe UI'
plt.rcParams['font.size'] = 10

class ExpenseTrackerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("💰 Personal Expense Tracker")
        self.root.state('zoomed') 
        self.root.geometry("1400x800")
        
        # color scheme
        self.colors = {
            'bg': '#f5f5f5',
            'fg': '#2c3e50',
            'accent': '#2c3e50',
            'accent_light': '#34495e',
            'success': '#27ae60',
            'danger': '#e74c3c',
            'warning': '#f39c12',
            'card_bg': '#ffffff',
            'border': '#e0e0e0',
            'income': '#27ae60',
            'expense': '#e74c3c',
            'header_bg': '#2c3e50',
            'header_fg': '#ffffff',
            'button_hover': '#34495e'
        }
        
        self.root.configure(bg=self.colors['bg'])
        
        # Configure ttk styles
        self.setup_styles()
        
        # Initialize logic module
        self.logic = ExpenseTrackerLogic()
        
        # Setup GUI
        self.setup_gui()
        
        # Load initial data
        self.update_month_filters()
        self.refresh_table()
        self.update_summary()
        self.update_quick_stats()
        
    def setup_styles(self):
        """Configure clean ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        style.configure('TNotebook', background=self.colors['bg'], borderwidth=0)
        style.configure('TNotebook.Tab', background=self.colors['card_bg'], 
                       foreground=self.colors['fg'], padding=[20, 10], font=('Segoe UI', 10))
        style.map('TNotebook.Tab', background=[('selected', self.colors['accent'])],
                 foreground=[('selected', 'white')])
        
        style.configure('TLabel', background=self.colors['bg'], foreground=self.colors['fg'], font=('Segoe UI', 10))
        style.configure('TLabelframe', background=self.colors['card_bg'], foreground=self.colors['fg'], 
                       font=('Segoe UI', 10, 'bold'), borderwidth=1, relief='solid')
        style.configure('TLabelframe.Label', background=self.colors['card_bg'], foreground=self.colors['accent'])
        
        style.configure('TButton', background=self.colors['accent'], foreground='white',
                       borderwidth=0, focuscolor='none', font=('Segoe UI', 9, 'bold'), padding=8)
        style.map('TButton', background=[('active', self.colors['button_hover'])])
        
        style.configure('TEntry', fieldbackground='white', foreground=self.colors['fg'],
                       borderwidth=1, focuscolor=self.colors['accent'])
        
        style.configure('TCombobox', fieldbackground='white', foreground=self.colors['fg'],
                       selectbackground=self.colors['accent'])
        
        style.configure('Treeview', background='white', foreground=self.colors['fg'],
                       fieldbackground='white', borderwidth=1)
        style.configure('Treeview.Heading', background=self.colors['accent'], foreground='white',
                       font=('Segoe UI', 9, 'bold'), padding=5)
        style.map('Treeview', background=[('selected', self.colors['accent'])],
                 foreground=[('selected', 'white')])
        
    def setup_gui(self):
        """Setup all GUI components"""
        # Create main container
        main_container = ttk.Frame(self.root)
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create header
        self.create_header(main_container)
        
        # Create notebook (tabs)
        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(fill='both', expand=True, pady=(10, 0))
        
        # Create tabs
        self.setup_add_tab()
        self.setup_view_tab()
        self.setup_summary_tab()
        
    def create_header(self, parent):
        """Create professional header with statistics"""
        header_frame = tk.Frame(parent, bg=self.colors['header_bg'], height=90)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        # Title
        title_label = tk.Label(header_frame, text="💰 EXPENSE TRACKER", 
                               font=('Segoe UI', 20, 'bold'), 
                               bg=self.colors['header_bg'], fg=self.colors['header_fg'])
        title_label.pack(side='left', padx=30, pady=25)
        
        # Quick stats
        self.quick_stats_frame = tk.Frame(header_frame, bg=self.colors['header_bg'])
        self.quick_stats_frame.pack(side='right', padx=30, pady=20)
        
        self.balance_label = tk.Label(self.quick_stats_frame, text="Balance: Rs 0", 
                                      font=('Segoe UI', 14, 'bold'), 
                                      bg=self.colors['header_bg'], fg=self.colors['header_fg'])
        self.balance_label.pack(side='left', padx=15)
        
        self.income_label = tk.Label(self.quick_stats_frame, text="Income: Rs 0", 
                                     font=('Segoe UI', 12), 
                                     bg=self.colors['header_bg'], fg='#a8e6cf')
        self.income_label.pack(side='left', padx=15)
        
        self.expense_label = tk.Label(self.quick_stats_frame, text="Expense: Rs 0", 
                                      font=('Segoe UI', 12), 
                                      bg=self.colors['header_bg'], fg='#ffb3ba')
        self.expense_label.pack(side='left', padx=15)
        
    def setup_add_tab(self):
        """Setup the Add Transaction tab with dynamic categories"""
        self.add_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.add_frame, text="➕ ADD TRANSACTION")
        
        # Center container
        center_frame = tk.Frame(self.add_frame, bg=self.colors['bg'])
        center_frame.pack(expand=True)
        
        # Form Frame
        form_frame = tk.Frame(center_frame, bg=self.colors['card_bg'], relief='solid', 
                             bd=1, highlightbackground=self.colors['border'])
        form_frame.pack(padx=40, pady=40, fill='both')
        
        # Title
        title = tk.Label(form_frame, text="New Transaction", 
                        font=('Segoe UI', 18, 'bold'), 
                        bg=self.colors['card_bg'], fg=self.colors['accent'])
        title.grid(row=0, column=0, columnspan=2, pady=(20, 30), sticky='w', padx=30)
        
        # Date
        tk.Label(form_frame, text="Date (YYYY-MM-DD):", font=('Segoe UI', 11), 
                bg=self.colors['card_bg'], fg=self.colors['fg']).grid(row=1, column=0, sticky='w', pady=10, padx=30)
        self.date_entry = tk.Entry(form_frame, width=30, font=('Segoe UI', 11),
                                   bg='white', fg=self.colors['fg'], insertbackground=self.colors['fg'],
                                   relief='solid', bd=1)
        self.date_entry.grid(row=1, column=1, pady=10, padx=10, sticky='w')
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        # Type (Income/Expense) with dynamic category update
        tk.Label(form_frame, text="Type:", font=('Segoe UI', 11), 
                bg=self.colors['card_bg'], fg=self.colors['fg']).grid(row=2, column=0, sticky='w', pady=10, padx=30)
        self.type_var = tk.StringVar(value="Expense")
        type_frame = tk.Frame(form_frame, bg=self.colors['card_bg'])
        type_frame.grid(row=2, column=1, pady=10, padx=10, sticky='w')
        
        # Income radio button
        self.income_radio = tk.Radiobutton(type_frame, text="💰 Income", variable=self.type_var, value="Income",
                       bg=self.colors['card_bg'], fg=self.colors['fg'], selectcolor='white',
                       activebackground=self.colors['card_bg'], font=('Segoe UI', 10),
                       command=self.update_category_dropdown)
        self.income_radio.pack(side='left')
        
        # Expense radio button
        self.expense_radio = tk.Radiobutton(type_frame, text="💸 Expense", variable=self.type_var, value="Expense",
                        bg=self.colors['card_bg'], fg=self.colors['fg'], selectcolor='white',
                        activebackground=self.colors['card_bg'], font=('Segoe UI', 10),
                        command=self.update_category_dropdown)
        self.expense_radio.pack(side='left', padx=20)
        
        # Category
        tk.Label(form_frame, text="Category:", font=('Segoe UI', 11), 
                bg=self.colors['card_bg'], fg=self.colors['fg']).grid(row=3, column=0, sticky='w', pady=10, padx=30)
        self.category_combo = ttk.Combobox(form_frame, width=27, font=('Segoe UI', 11))
        self.category_combo.grid(row=3, column=1, pady=10, padx=10, sticky='w')
        
        # Set initial categories
        self.update_category_dropdown()
        
        # Amount
        tk.Label(form_frame, text="Amount (Rs):", font=('Segoe UI', 11), 
                bg=self.colors['card_bg'], fg=self.colors['fg']).grid(row=4, column=0, sticky='w', pady=10, padx=30)
        self.amount_entry = tk.Entry(form_frame, width=30, font=('Segoe UI', 11),
                                     bg='white', fg=self.colors['fg'], insertbackground=self.colors['fg'],
                                     relief='solid', bd=1)
        self.amount_entry.grid(row=4, column=1, pady=10, padx=10, sticky='w')
        
        # Description
        tk.Label(form_frame, text="Description:", font=('Segoe UI', 11), 
                bg=self.colors['card_bg'], fg=self.colors['fg']).grid(row=5, column=0, sticky='w', pady=10, padx=30)
        self.desc_entry = tk.Entry(form_frame, width=30, font=('Segoe UI', 11),
                                   bg='white', fg=self.colors['fg'], insertbackground=self.colors['fg'],
                                   relief='solid', bd=1)
        self.desc_entry.grid(row=5, column=1, pady=10, padx=10, sticky='w')
        
        # Buttons
        button_frame = tk.Frame(form_frame, bg=self.colors['card_bg'])
        button_frame.grid(row=6, column=0, columnspan=2, pady=30)
        
        add_btn = tk.Button(button_frame, text="💾 ADD TRANSACTION", command=self.add_transaction,
                           bg=self.colors['accent'], fg='white', font=('Segoe UI', 11, 'bold'),
                           padx=25, pady=10, relief='flat', cursor='hand2',
                           activebackground=self.colors['button_hover'], activeforeground='white')
        add_btn.pack(side='left', padx=10)
        
        clear_btn = tk.Button(button_frame, text="🗑️ CLEAR FORM", command=self.clear_form,
                             bg='#95a5a6', fg='white', font=('Segoe UI', 11),
                             padx=25, pady=10, relief='flat', cursor='hand2',
                             activebackground='#7f8c8d', activeforeground='white')
        clear_btn.pack(side='left', padx=10)
    
    def update_category_dropdown(self):
        """Update category dropdown based on transaction type (Income/Expense)"""
        if self.type_var.get() == "Income":
            # Income categories
            income_categories = [
                '💰 Salary', 
                '💼 Freelance', 
                '📈 Investment', 
                '🎁 Gift', 
                '🏦 Interest', 
                '💵 Bonus', 
                '🏆 Prize', 
                '💻 Online Work',
                '📊 Business',
                '💰 Other Income'
            ]
            self.category_combo['values'] = income_categories
            self.category_combo.set('💰 Salary')
        else:
            # Expense categories
            expense_categories = [
                '🍔 Food & Dining',
                '🚗 Transport',
                '🛍️ Shopping',
                '🎬 Entertainment',
                '💡 Bills & Utilities',
                '🏠 Rent/Mortgage',
                '🏥 Healthcare',
                '📚 Education',
                '✈️ Travel',
                '💪 Fitness',
                '📱 Electronics',
                '🎁 Gifts',
                '💸 Other Expenses'
            ]
            self.category_combo['values'] = expense_categories
            self.category_combo.set('🍔 Food & Dining')
        
    def setup_view_tab(self):
        """Setup the View Transactions tab"""
        self.view_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.view_frame, text="📋 VIEW TRANSACTIONS")
        
        # Filter Frame
        filter_frame = tk.Frame(self.view_frame, bg=self.colors['card_bg'], relief='solid', bd=1)
        filter_frame.pack(fill='x', padx=20, pady=15)
        
        tk.Label(filter_frame, text="Filter by Month:", bg=self.colors['card_bg'], 
                fg=self.colors['fg'], font=('Segoe UI', 11, 'bold')).pack(side='left', padx=15, pady=10)
        self.filter_month = ttk.Combobox(filter_frame, width=15, font=('Segoe UI', 10))
        self.filter_month.pack(side='left', padx=5, pady=10)
        self.filter_month.set('All')
        self.filter_month.bind('<<ComboboxSelected>>', lambda e: self.refresh_table())
        
        tk.Label(filter_frame, text="Filter by Type:", bg=self.colors['card_bg'], 
                fg=self.colors['fg'], font=('Segoe UI', 11, 'bold')).pack(side='left', padx=15, pady=10)
        self.filter_type = ttk.Combobox(filter_frame, width=12, values=['All', 'Income', 'Expense'],
                                        font=('Segoe UI', 10))
        self.filter_type.pack(side='left', padx=5, pady=10)
        self.filter_type.set('All')
        self.filter_type.bind('<<ComboboxSelected>>', lambda e: self.refresh_table())
        
        # Buttons
        export_btn = tk.Button(filter_frame, text="📤 EXPORT TO EXCEL", command=self.export_to_excel,
                              bg=self.colors['success'], fg='white', font=('Segoe UI', 10, 'bold'),
                              padx=15, pady=5, relief='flat', cursor='hand2')
        export_btn.pack(side='right', padx=10, pady=10)
        
        delete_btn = tk.Button(filter_frame, text="🗑️ DELETE SELECTED", command=self.delete_selected,
                              bg=self.colors['danger'], fg='white', font=('Segoe UI', 10, 'bold'),
                              padx=15, pady=5, relief='flat', cursor='hand2')
        delete_btn.pack(side='right', padx=5, pady=10)
        
        # Treeview (Table)
        table_frame = tk.Frame(self.view_frame, bg=self.colors['bg'])
        table_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        scrollbar = ttk.Scrollbar(table_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.tree = ttk.Treeview(table_frame, columns=('ID', 'Date', 'Type', 'Category', 'Amount', 'Description'), 
                                 show='headings', yscrollcommand=scrollbar.set, height=18)
        scrollbar.config(command=self.tree.yview)
        
        # Define columns
        columns = [
            ('ID', 50), ('Date', 100), ('Type', 80), 
            ('Category', 150), ('Amount', 100), ('Description', 450)
        ]
        
        for col, width in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width)
        
        self.tree.pack(fill='both', expand=True)
        
    def setup_summary_tab(self):
        """Setup the Summary & Charts tab with smaller elements to fit"""
        self.summary_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.summary_frame, text="📊 SUMMARY & CHARTS")
        
      
        left_panel = tk.Frame(self.summary_frame, bg=self.colors['bg'], width=380)
        left_panel.pack(side='left', fill='both', padx=8, pady=8)
        left_panel.pack_propagate(False)
        
        right_panel = tk.Frame(self.summary_frame, bg=self.colors['bg'])
        right_panel.pack(side='right', fill='both', expand=True, padx=8, pady=8)
        
        # FIRST FRAME - SUMMARY 
        stats_frame = tk.Frame(left_panel, bg=self.colors['card_bg'], relief='solid', bd=1)
        stats_frame.pack(fill='x', pady=(0, 6))
        
   
        tk.Label(stats_frame, text="📊 MONTHLY SUMMARY", font=('Segoe UI', 11, 'bold'),
                bg=self.colors['card_bg'], fg=self.colors['accent']).pack(pady=6)
        
      
        self.stats_label = tk.Label(stats_frame, text="", font=('Courier', 9), 
                                    bg=self.colors['card_bg'], fg=self.colors['fg'],
                                    justify='left')
        self.stats_label.pack(pady=5, padx=12)
        
       
        separator = tk.Frame(stats_frame, bg=self.colors['border'], height=1)
        separator.pack(fill='x', padx=10, pady=4)
        
        # SECOND FRAME - MONTH SELECTOR 
        month_frame = tk.Frame(left_panel, bg=self.colors['card_bg'], relief='solid', bd=1)
        month_frame.pack(fill='x', pady=5)
        
        tk.Label(month_frame, text="Select Month:", bg=self.colors['card_bg'], 
                fg=self.colors['fg'], font=('Segoe UI', 9, 'bold')).pack(side='left', padx=10, pady=6)
        self.summary_month = ttk.Combobox(month_frame, width=12, font=('Segoe UI', 9))
        self.summary_month.pack(side='left', padx=5, pady=6)
        self.summary_month.set('All')
        self.summary_month.bind('<<ComboboxSelected>>', lambda e: self.update_summary())
        
        # THIRD FRAME - CHART BUTTONS 
        chart_buttons_frame = tk.Frame(left_panel, bg=self.colors['bg'])
        chart_buttons_frame.pack(pady=10)
        
        # Pie Chart Button 
        pie_btn = tk.Button(chart_buttons_frame, text="📊 EXPENSE BY CATEGORY", command=self.show_pie_chart,
                           bg=self.colors['accent'], fg='white', font=('Segoe UI', 9, 'bold'),
                           padx=12, pady=6, relief='flat', cursor='hand2', width=20)
        pie_btn.pack(pady=3)
        
        # Bar Chart Button
        trend_btn = tk.Button(chart_buttons_frame, text="📈 MONTHLY INCOME VS EXPENSE", command=self.show_bar_chart,
                             bg=self.colors['warning'], fg='white', font=('Segoe UI', 9, 'bold'),
                             padx=12, pady=6, relief='flat', cursor='hand2', width=30)
        trend_btn.pack(pady=3)
        
        # Chart display area (right panel)
        self.chart_frame = tk.Frame(right_panel, bg=self.colors['card_bg'], relief='solid', bd=1)
        self.chart_frame.pack(fill='both', expand=True)
        
        # Initial chart message
        self.chart_label = tk.Label(self.chart_frame, text="Click a button above to view charts", 
                                   font=('Segoe UI', 10), bg=self.colors['card_bg'], fg=self.colors['fg'])
        self.chart_label.pack(expand=True)
        
    def add_transaction(self):
        """Handle adding a new transaction"""
        # Get values
        date = self.date_entry.get()
        trans_type = self.type_var.get()
        category = self.category_combo.get()
        amount_str = self.amount_entry.get()
        description = self.desc_entry.get()
        
        # Validate
        if not date or not amount_str:
            messagebox.showerror("Error", "Please fill Date and Amount!", parent=self.root)
            return
        
        # Validate date
        if not self.logic.validate_date(date):
            messagebox.showerror("Error", "Invalid date format! Use YYYY-MM-DD", parent=self.root)
            return
        
        # Validate amount
        is_valid, amount = self.logic.validate_amount(amount_str)
        if not is_valid:
            messagebox.showerror("Error", "Amount must be a positive number!", parent=self.root)
            return
        
        # Add transaction
        if self.logic.add_transaction(date, trans_type, category, amount, description):
            messagebox.showinfo("Success", "Transaction added successfully!", parent=self.root)
            self.clear_form()
            self.refresh_table()
            self.update_summary()
            self.update_quick_stats()
            self.update_month_filters()
        else:
            messagebox.showerror("Error", "Failed to add transaction!", parent=self.root)
    
    def clear_form(self):
        """Clear the add transaction form"""
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.type_var.set("Expense")
        self.update_category_dropdown() 
        self.amount_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)
    
    def refresh_table(self):
        """Refresh the transactions table - Auto refreshes when filters change"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get filtered data
        month = self.filter_month.get() if hasattr(self, 'filter_month') else 'All'
        trans_type = self.filter_type.get() if hasattr(self, 'filter_type') else 'All'
        
        df = self.logic.get_filtered_data(month=month, trans_type=trans_type)
        
        # Add to table if there's data
        if not df.empty:
            for idx, row in df.iterrows():
                try:
                    amount_val = row.get('Amount', 0)
                    trans_type_val = row.get('Type', '')
                    
                    if trans_type_val == 'Income':
                        amount_display = f"+ Rs {amount_val:.2f}"
                    else:
                        amount_display = f" - Rs {amount_val:.2f}"
                    
                    self.tree.insert('', 'end', values=(
                        idx, 
                        row.get('Date', ''), 
                        row.get('Type', ''), 
                        row.get('Category', ''), 
                        amount_display, 
                        row.get('Description', '')
                    ))
                except Exception as e:
                    print(f"Error adding row: {e}")
                    continue
        
        # Update quick stats after refresh
        self.update_quick_stats()
    
    def update_quick_stats(self):
        """Update header quick statistics"""
        summary = self.logic.get_summary()
        
        self.balance_label.config(text=f"Balance:  Rs {summary['balance']:,.2f}")
        self.income_label.config(text=f"Income:  Rs {summary['income']:,.2f}")
        self.expense_label.config(text=f"Expense:  Rs {summary['expense']:,.2f}")
        
        # Color coding for balance
        if summary['balance'] >= 0:
            self.balance_label.config(fg='#a8e6cf')
        else:
            self.balance_label.config(fg='#ffb3ba')
    
    def delete_selected(self):
        """Delete selected transaction"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a transaction to delete!", parent=self.root)
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this transaction?", parent=self.root):
           
            item = self.tree.item(selected[0])
            idx = item['values'][0]
            
            # Delete
            if self.logic.delete_transaction(idx):
                messagebox.showinfo("Success", "Transaction deleted!", parent=self.root)
                self.refresh_table()
                self.update_summary()
                self.update_month_filters()
                self.update_quick_stats()
            
                self.clear_chart()
            else:
                messagebox.showerror("Error", "Failed to delete transaction!", parent=self.root)
    
    def clear_chart(self):
        """Clear the chart display"""
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        self.chart_label = tk.Label(self.chart_frame, text="Click a button above to view charts", 
                                   font=('Segoe UI', 10), bg=self.colors['card_bg'], fg=self.colors['fg'])
        self.chart_label.pack(expand=True)
    
    def update_summary(self):
        """Update the summary display with compact formatting"""
        month = self.summary_month.get() if hasattr(self, 'summary_month') else 'All'
        
        if month == 'All':
            month = None
        
        summary = self.logic.get_summary(month=month)
        
        # Get total transactions count
        df = self.logic.get_filtered_data(month=month)
        transaction_count = len(df)
        
        # Get top category
        category_expenses = self.logic.get_category_expenses(month=month)
        top_category = category_expenses.idxmax() if not category_expenses.empty else "N/A"
        top_amount = category_expenses.max() if not category_expenses.empty else 0
        
        # Compact summary text
        stats_text = f"""
{'─'*32}
📊 FINANCIAL SUMMARY
{'─'*32}

💰 Income:     Rs {summary['income']:>10,.2f}
💸 Expense:    Rs {summary['expense']:>10,.2f}
📈 Balance:    Rs {summary['balance']:>10,.2f}

{'─'*32}
📋 Transactions: {transaction_count:>4}
🏆 Top Category: {top_category[:15]}
   (${top_amount:>8,.2f})

{'─'*32}
        """
        
        self.stats_label.config(text=stats_text)
    
    def update_month_filters(self):
        """Update month filter dropdowns"""
        months = self.logic.get_available_months()
        
        if hasattr(self, 'filter_month'):
            current = self.filter_month.get()
            self.filter_month['values'] = ['All'] + months
            if current not in ['All'] + months:
                self.filter_month.set('All')
        
        if hasattr(self, 'summary_month'):
            current = self.summary_month.get()
            self.summary_month['values'] = ['All'] + months
            if current not in ['All'] + months:
                self.summary_month.set('All')
    
    def export_to_excel(self):
        """Export data to Excel/CSV"""
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[
                    ("Excel files", "*.xlsx"),
                    ("CSV files", "*.csv")
                ],
                initialfile=f"expenses_{datetime.now().strftime('%Y%m%d')}"
            )
            
            if filename:
                format_type = 'csv' if filename.endswith('.csv') else 'excel'
                
                if self.logic.export_data(filename, format_type):
                    messagebox.showinfo("Success", f"Exported to {filename}", parent=self.root)
                else:
                    messagebox.showerror("Error", "No data to export!", parent=self.root)
                    
        except Exception as e:
            messagebox.showerror("Error", f"Export failed: {str(e)}", parent=self.root)
    
    def show_pie_chart(self):
        """Display pie chart of expenses by category"""
        month = self.summary_month.get() if hasattr(self, 'summary_month') else 'All'
        
        if month == 'All':
            month = None
        
        category_totals = self.logic.get_category_expenses(month=month)
        
        if category_totals.empty:
            messagebox.showinfo("Info", "No expense data for selected period!", parent=self.root)
            return
        
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
       
        fig = Figure(figsize=(8, 6), facecolor='white', dpi=100)
        ax = fig.add_subplot(111)
        
        colors = ['#2c3e50', '#34495e', '#3b5a7a', '#4a6a8a', '#5a7a9a', '#6a8aaa', '#7a9aba', '#8aaaca']
        wedges, texts, autotexts = ax.pie(
            category_totals.values, 
            labels=category_totals.index, 
            autopct='%1.1f%%', 
            colors=colors[:len(category_totals)], 
            startangle=90,
            textprops={'fontsize': 10, 'fontweight': 'bold'}
        )
        
    
        for text in texts:
            text.set_color(self.colors['fg'])
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        title = f'Expense Distribution by Category'
        if month:
            title += f'\n{month}'
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20, color=self.colors['accent'])
        
        plt.tight_layout()
        
        # Display chart
        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)
    
    def show_bar_chart(self):
        """Display bar chart of monthly trends"""
        monthly = self.logic.get_monthly_trend()
        
        if monthly.empty:
            messagebox.showinfo("Info", "No data for chart! Please add some transactions.", parent=self.root)
            return
        
        # Clear previous chart
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        # Create figure
        fig = Figure(figsize=(10, 6), facecolor='white', dpi=100)
        ax = fig.add_subplot(111)
        
        # Prepare data
        months = monthly.index.tolist()
        x = range(len(months))
        
        # Get income and expense values
        income_values = monthly['Income'].tolist() if 'Income' in monthly.columns else [0] * len(months)
        expense_values = monthly['Expense'].tolist() if 'Expense' in monthly.columns else [0] * len(months)
        
        # Create bar chart with dark blue theme
        width = 0.35
        bars1 = ax.bar([i - width/2 for i in x], income_values, width, 
                       label='Income', color=self.colors['success'], alpha=0.8)
        bars2 = ax.bar([i + width/2 for i in x], expense_values, width, 
                       label='Expense', color=self.colors['danger'], alpha=0.8)
        
        # Style the chart
        ax.set_xlabel('Month', fontsize=12, fontweight='bold', color=self.colors['accent'])
        ax.set_ylabel('Amount (Rs)', fontsize=12, fontweight='bold', color=self.colors['accent'])
        ax.set_title('Monthly Income vs Expenses', fontsize=14, fontweight='bold', pad=20, color=self.colors['accent'])
        ax.set_xticks(x)
        ax.set_xticklabels(months, rotation=45, ha='right')
        ax.legend(loc='upper left', fontsize=10)
        ax.grid(True, alpha=0.3, axis='y', linestyle='--')
        
        # Add value labels on bars
        for bar in bars1:
            height = bar.get_height()
            if height > 0:
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'Rs {height:,.0f}', ha='center', va='bottom', fontsize=9)
        
        for bar in bars2:
            height = bar.get_height()
            if height > 0:
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'Rs {height:,.0f}', ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        
        # Display chart
        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)


def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = ExpenseTrackerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()