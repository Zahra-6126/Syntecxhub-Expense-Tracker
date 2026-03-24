"""
Expense Tracker - Logic Module
Handles all data operations, calculations, and file I/O
"""

import pandas as pd
import csv
import os
from datetime import datetime
from typing import List, Dict, Tuple, Optional

class ExpenseTrackerLogic:
    def __init__(self, filename: str = "expenses.csv"):
        
        self.filename = filename
        self._initialize_file()
    
    def _initialize_file(self):
        """Create CSV file with headers if it doesn't exist or is empty"""
       
        if not os.path.exists(self.filename):
            self._create_new_file()
        else:
            try:
                df = pd.read_csv(self.filename)
                if df.empty or 'Date' not in df.columns:
                    self._create_new_file()
            except Exception:
                self._create_new_file()
    
    def _create_new_file(self):
        """Create a new CSV file with proper headers"""
        with open(self.filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Date', 'Type', 'Category', 'Amount', 'Description'])
    
    def load_data(self) -> pd.DataFrame:
        try:
            df = pd.read_csv(self.filename)
            # Ensure required columns exist
            required_columns = ['Date', 'Type', 'Category', 'Amount', 'Description']
            for col in required_columns:
                if col not in df.columns:
                    self._create_new_file()
                    return pd.DataFrame(columns=required_columns)
            return df
        except Exception as e:
            print(f"Error loading data: {e}")
            return pd.DataFrame(columns=['Date', 'Type', 'Category', 'Amount', 'Description'])
    
    def add_transaction(self, date: str, trans_type: str, category: str, 
                        amount: float, description: str) -> bool:
        """
        Add a new transaction to the CSV file
        
        Args:
            date: Transaction date (YYYY-MM-DD)
            trans_type: 'Income' or 'Expense'
            category: Category name
            amount: Transaction amount
            description: Transaction description
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            with open(self.filename, 'a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow([date, trans_type, category, amount, description])
            return True
        except Exception as e:
            print(f"Error adding transaction: {e}")
            return False
    
    def delete_transaction(self, index: int) -> bool:
        """
        Delete a transaction by its index
        
        Args:
            index: Row index to delete
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            df = self.load_data()
            if df.empty:
                return False
            
            # Check if index exists
            if 0 <= index < len(df):
                df = df.drop(index)
                df.to_csv(self.filename, index=False)
                return True
            return False
        except Exception as e:
            print(f"Error deleting transaction: {e}")
            return False
    
    def get_filtered_data(self, month: Optional[str] = None, 
                          trans_type: Optional[str] = None) -> pd.DataFrame:
        
        df = self.load_data()
        
        if df.empty:
            return df
        
        # month filter
        if month and month != 'All':
            try:
                df = df[df['Date'].str[:7] == month]
            except Exception:
                pass
        
        # type filter
        if trans_type and trans_type != 'All':
            try:
                df = df[df['Type'] == trans_type]
            except Exception:
                pass
        
        return df
    
    def get_summary(self, month: Optional[str] = None) -> Dict[str, float]:
        
        df = self.get_filtered_data(month=month)
        
        if df.empty:
            return {'income': 0, 'expense': 0, 'balance': 0}
        
        try:
            income = df[df['Type'] == 'Income']['Amount'].sum()
            expense = df[df['Type'] == 'Expense']['Amount'].sum()
        except Exception:
            income = 0
            expense = 0
        
        balance = income - expense
        
        return {'income': income, 'expense': expense, 'balance': balance}
    
    def get_category_expenses(self, month: Optional[str] = None) -> pd.Series:
       
        df = self.get_filtered_data(month=month)
        
        if df.empty:
            return pd.Series()
        
        try:
            # Filter only expenses
            expenses = df[df['Type'] == 'Expense']
            
            if expenses.empty:
                return pd.Series()
            
            # Group by category
            return expenses.groupby('Category')['Amount'].sum()
        except Exception:
            return pd.Series()
    
    def get_monthly_trend(self) -> pd.DataFrame:
        
        df = self.load_data()
        
        if df.empty:
            return pd.DataFrame()
        
        try:
            # Add month column
            df['Month'] = df['Date'].str[:7]
            
            # Group by month and type
            monthly = df.groupby(['Month', 'Type'])['Amount'].sum().unstack().fillna(0)
            return monthly
        except Exception:
            return pd.DataFrame()
    
    def get_available_months(self) -> List[str]:
        
        df = self.load_data()
        
        if df.empty:
            return []
        
        try:
            months = sorted(df['Date'].str[:7].unique())
            return months
        except Exception:
            return []
    
    def export_data(self, filename: str, format: str = 'excel') -> bool:
       
        try:
            df = self.load_data()
            
            if df.empty:
                return False
            
            if format == 'csv':
                df.to_csv(filename, index=False)
            else:
                df.to_excel(filename, index=False, engine='openpyxl')
            
            return True
        except Exception as e:
            print(f"Error exporting data: {e}")
            return False
    
    def validate_amount(self, amount: str) -> Tuple[bool, Optional[float]]:
       
        try:
            amount_value = float(amount)
            if amount_value <= 0:
                return False, None
            return True, amount_value
        except ValueError:
            return False, None
    
    def validate_date(self, date: str) -> bool:
       
        try:
            datetime.strptime(date, "%Y-%m-%d")
            return True
        except ValueError:
            return False