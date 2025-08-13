import streamlit as st
import pickle
import os
import pathlib
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import time

# Page configuration
st.set_page_config(
    page_title="🏦 Bank Management System",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful styling
st.markdown("""
<style>
    /* Main container styling */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    
    .main-header h1 {
        font-size: 3rem;
        font-weight: bold;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .main-header p {
        font-size: 1.2rem;
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
    }
    
    /* Card styling */
    .feature-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        transition: transform 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
    }
    
    .success-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .warning-card {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .info-card {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        color: #333;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: bold;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }
    
    /* Input styling */
    .stTextInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        transition: border-color 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 0.2rem rgba(102, 126, 234, 0.25);
    }
    
    .stNumberInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        transition: border-color 0.3s ease;
    }
    
    .stNumberInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 0.2rem rgba(102, 126, 234, 0.25);
    }
    
    /* Selectbox styling */
    .stSelectbox > div > div > div {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Metrics styling */
    .metric-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    /* Animation */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .fade-in {
        animation: fadeIn 0.5s ease-out;
    }
</style>
""", unsafe_allow_html=True)

class Account:
    def __init__(self):
        self.accNo = 0
        self.name = ''
        self.deposit = 0
        self.type = ''
        self.created_date = datetime.now()
        self.transactions = []
    
    def createAccount(self, accNo, name, accType, deposit):
        self.accNo = accNo
        self.name = name
        self.type = accType
        self.deposit = deposit
        self.created_date = datetime.now()
        self.transactions = [{
            'date': datetime.now(),
            'type': 'Initial Deposit',
            'amount': deposit,
            'balance': deposit
        }]
        return True
    
    def showAccount(self):
        return {
            'Account Number': self.accNo,
            'Account Holder Name': self.name,
            'Type of Account': self.type,
            'Balance': f"₹{self.deposit:,}",
            'Created Date': self.created_date.strftime("%Y-%m-%d %H:%M:%S")
        }
    
    def modifyAccount(self, name, accType, deposit):
        self.name = name
        self.type = accType
        self.deposit = deposit
        
    def depositAmount(self, amount):
        self.deposit += amount
        self.transactions.append({
            'date': datetime.now(),
            'type': 'Deposit',
            'amount': amount,
            'balance': self.deposit
        })
    
    def withdrawAmount(self, amount):
        if amount <= self.deposit:
            self.deposit -= amount
            self.transactions.append({
                'date': datetime.now(),
                'type': 'Withdrawal',
                'amount': -amount,
                'balance': self.deposit
            })
            return True
        return False
    
    def getTransactionHistory(self):
        return self.transactions
    
    def getAccountNo(self):
        return self.accNo
    
    def getAcccountHolderName(self):
        return self.name
    
    def getAccountType(self):
        return self.type
    
    def getDeposit(self):
        return self.deposit

class BankManagementSystem:
    def __init__(self):
        self.data_file = "accounts.data"
    
    def writeAccountsFile(self, account):
        file = pathlib.Path(self.data_file)
        if file.exists():
            infile = open(self.data_file, 'rb')
            oldlist = pickle.load(infile)
            oldlist.append(account)
            infile.close()
            os.remove(self.data_file)
        else:
            oldlist = [account]
        
        outfile = open('newaccounts.data', 'wb')
        pickle.dump(oldlist, outfile)
        outfile.close()
        os.rename('newaccounts.data', self.data_file)
    
    def readAccountsFile(self):
        file = pathlib.Path(self.data_file)
        if file.exists():
            infile = open(self.data_file, 'rb')
            mylist = pickle.load(infile)
            infile.close()
            return mylist
        return []
    
    def createAccount(self, accNo, name, accType, deposit):
        # Validate minimum deposit
        if accType == 'S' and deposit < 500:
            return False, "Minimum deposit for Savings account is ₹500"
        elif accType == 'C' and deposit < 1000:
            return False, "Minimum deposit for Current account is ₹1000"
        
        # Check if account number already exists
        accounts = self.readAccountsFile()
        for account in accounts:
            if account.accNo == accNo:
                return False, "Account number already exists"
        
        account = Account()
        account.createAccount(accNo, name, accType, deposit)
        self.writeAccountsFile(account)
        return True, "Account created successfully!"
    
    def depositAmount(self, accNo, amount):
        accounts = self.readAccountsFile()
        for account in accounts:
            if account.accNo == accNo:
                account.depositAmount(amount)
                self.updateAccountsFile(accounts)
                return True, f"₹{amount:,} deposited successfully!"
        return False, "Account not found"
    
    def withdrawAmount(self, accNo, amount):
        accounts = self.readAccountsFile()
        for account in accounts:
            if account.accNo == accNo:
                if account.withdrawAmount(amount):
                    self.updateAccountsFile(accounts)
                    return True, f"₹{amount:,} withdrawn successfully!"
                else:
                    return False, "Insufficient balance"
        return False, "Account not found"
    
    def getBalance(self, accNo):
        accounts = self.readAccountsFile()
        for account in accounts:
            if account.accNo == accNo:
                return True, account.deposit
        return False, 0
    
    def getAllAccounts(self):
        return self.readAccountsFile()
    
    def deleteAccount(self, accNo):
        accounts = self.readAccountsFile()
        newlist = []
        for account in accounts:
            if account.accNo != accNo:
                newlist.append(account)
        
        if len(newlist) < len(accounts):
            self.updateAccountsFile(newlist)
            return True, "Account deleted successfully!"
        return False, "Account not found"
    
    def modifyAccount(self, accNo, name, accType, deposit):
        accounts = self.readAccountsFile()
        for account in accounts:
            if account.accNo == accNo:
                account.modifyAccount(name, accType, deposit)
                self.updateAccountsFile(accounts)
                return True, "Account modified successfully!"
        return False, "Account not found"
    
    def updateAccountsFile(self, accounts):
        outfile = open('newaccounts.data', 'wb')
        pickle.dump(accounts, outfile)
        outfile.close()
        os.rename('newaccounts.data', self.data_file)
    
    def getAccountDetails(self, accNo):
        accounts = self.readAccountsFile()
        for account in accounts:
            if account.accNo == accNo:
                return account
        return None

def main():
    # Initialize bank system
    bank = BankManagementSystem()
    
    # Header
    st.markdown("""
    <div class="main-header fade-in">
        <h1>🏦 Bank Management System</h1>
        <p>Modern Banking Solutions with Advanced Analytics</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.markdown("""
    <div style="text-align: center; padding: 1rem;">
        <h2 style="color: white;">📋 Navigation</h2>
    </div>
    """, unsafe_allow_html=True)
    
    page = st.sidebar.selectbox(
        "Choose an option:",
        ["🏠 Dashboard", "➕ New Account", "💰 Deposit", "💸 Withdraw", "💳 Balance Enquiry", 
         "📊 All Accounts", "✏️ Modify Account", "🗑️ Delete Account", "📈 Analytics"]
    )
    
    # Dashboard
    if page == "🏠 Dashboard":
        st.markdown("""
        <div class="feature-card fade-in">
            <h2>📊 System Overview</h2>
        </div>
        """, unsafe_allow_html=True)
        
        accounts = bank.getAllAccounts()
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="metric-container">
                <h3>Total Accounts</h3>
                <h2>{len(accounts)}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            total_balance = sum(acc.deposit for acc in accounts)
            st.markdown(f"""
            <div class="metric-container">
                <h3>Total Balance</h3>
                <h2>₹{total_balance:,}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            savings_accounts = len([acc for acc in accounts if acc.type == 'S'])
            st.markdown(f"""
            <div class="metric-container">
                <h3>Savings Accounts</h3>
                <h2>{savings_accounts}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            current_accounts = len([acc for acc in accounts if acc.type == 'C'])
            st.markdown(f"""
            <div class="metric-container">
                <h3>Current Accounts</h3>
                <h2>{current_accounts}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        # Recent accounts table
        if accounts:
            st.markdown("### 📋 Recent Accounts")
            df = pd.DataFrame([
                {
                    'Account No': acc.accNo,
                    'Name': acc.name,
                    'Type': 'Savings' if acc.type == 'S' else 'Current',
                    'Balance': f"₹{acc.deposit:,}",
                    'Created': acc.created_date.strftime("%Y-%m-%d")
                }
                for acc in accounts[-5:]  # Show last 5 accounts
            ])
            st.dataframe(df, use_container_width=True)
    
    # New Account
    elif page == "➕ New Account":
        st.markdown("""
        <div class="feature-card fade-in">
            <h2>➕ Create New Account</h2>
        </div>
        """, unsafe_allow_html=True)
        
        with st.form("new_account_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                accNo = st.number_input("Account Number", min_value=1000, step=1)
                name = st.text_input("Account Holder Name")
            
            with col2:
                accType = st.selectbox("Account Type", ["S", "C"], format_func=lambda x: "Savings" if x == "S" else "Current")
                deposit = st.number_input("Initial Deposit", min_value=0, step=100)
            
            submit_button = st.form_submit_button("Create Account")
            
            if submit_button:
                if accNo and name and deposit > 0:
                    success, message = bank.createAccount(accNo, name, accType, deposit)
                    if success:
                        st.markdown(f"""
                        <div class="success-card">
                            <h3>✅ {message}</h3>
                            <p>Account Number: {accNo}</p>
                            <p>Account Holder: {name}</p>
                            <p>Account Type: {'Savings' if accType == 'S' else 'Current'}</p>
                            <p>Initial Deposit: ₹{deposit:,}</p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="warning-card">
                            <h3>❌ {message}</h3>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.error("Please fill all fields correctly")
    
    # Deposit
    elif page == "💰 Deposit":
        st.markdown("""
        <div class="feature-card fade-in">
            <h2>💰 Deposit Amount</h2>
        </div>
        """, unsafe_allow_html=True)
        
        with st.form("deposit_form"):
            accNo = st.number_input("Account Number", min_value=1000, step=1)
            amount = st.number_input("Amount to Deposit", min_value=1, step=100)
            
            submit_button = st.form_submit_button("Deposit")
            
            if submit_button:
                if accNo and amount > 0:
                    success, message = bank.depositAmount(accNo, amount)
                    if success:
                        st.markdown(f"""
                        <div class="success-card">
                            <h3>✅ {message}</h3>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Show updated balance
                        _, balance = bank.getBalance(accNo)
                        st.info(f"Updated Balance: ₹{balance:,}")
                    else:
                        st.markdown(f"""
                        <div class="warning-card">
                            <h3>❌ {message}</h3>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.error("Please enter valid account number and amount")
    
    # Withdraw
    elif page == "💸 Withdraw":
        st.markdown("""
        <div class="feature-card fade-in">
            <h2>💸 Withdraw Amount</h2>
        </div>
        """, unsafe_allow_html=True)
        
        with st.form("withdraw_form"):
            accNo = st.number_input("Account Number", min_value=1000, step=1)
            amount = st.number_input("Amount to Withdraw", min_value=1, step=100)
            
            submit_button = st.form_submit_button("Withdraw")
            
            if submit_button:
                if accNo and amount > 0:
                    success, message = bank.withdrawAmount(accNo, amount)
                    if success:
                        st.markdown(f"""
                        <div class="success-card">
                            <h3>✅ {message}</h3>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Show updated balance
                        _, balance = bank.getBalance(accNo)
                        st.info(f"Updated Balance: ₹{balance:,}")
                    else:
                        st.markdown(f"""
                        <div class="warning-card">
                            <h3>❌ {message}</h3>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.error("Please enter valid account number and amount")
    
    # Balance Enquiry
    elif page == "💳 Balance Enquiry":
        st.markdown("""
        <div class="feature-card fade-in">
            <h2>💳 Balance Enquiry</h2>
        </div>
        """, unsafe_allow_html=True)
        
        accNo = st.number_input("Enter Account Number", min_value=1000, step=1)
        
        if st.button("Check Balance"):
            if accNo:
                success, balance = bank.getBalance(accNo)
                if success:
                    st.markdown(f"""
                    <div class="info-card">
                        <h3>💰 Account Balance</h3>
                        <h2 style="color: #667eea; font-size: 2.5rem;">₹{balance:,}</h2>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Show account details
                    account = bank.getAccountDetails(accNo)
                    if account:
                        st.markdown("### Account Details")
                        details = account.showAccount()
                        for key, value in details.items():
                            st.write(f"**{key}:** {value}")
                else:
                    st.error("Account not found")
            else:
                st.error("Please enter account number")
    
    # All Accounts
    elif page == "📊 All Accounts":
        st.markdown("""
        <div class="feature-card fade-in">
            <h2>📊 All Account Holders</h2>
        </div>
        """, unsafe_allow_html=True)
        
        accounts = bank.getAllAccounts()
        
        if accounts:
            # Create DataFrame
            df = pd.DataFrame([
                {
                    'Account No': acc.accNo,
                    'Name': acc.name,
                    'Type': 'Savings' if acc.type == 'S' else 'Current',
                    'Balance': acc.deposit,
                    'Created Date': acc.created_date.strftime("%Y-%m-%d")
                }
                for acc in accounts
            ])
            
            # Display with formatting
            st.dataframe(
                df.assign(Balance=df['Balance'].apply(lambda x: f"₹{x:,}")),
                use_container_width=True
            )
            
            # Download option
            csv = df.to_csv(index=False)
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name="bank_accounts.csv",
                mime="text/csv"
            )
        else:
            st.info("No accounts found")
    
    # Modify Account
    elif page == "✏️ Modify Account":
        st.markdown("""
        <div class="feature-card fade-in">
            <h2>✏️ Modify Account</h2>
        </div>
        """, unsafe_allow_html=True)
        
        with st.form("modify_account_form"):
            accNo = st.number_input("Account Number", min_value=1000, step=1)
            name = st.text_input("New Account Holder Name")
            accType = st.selectbox("New Account Type", ["S", "C"], format_func=lambda x: "Savings" if x == "S" else "Current")
            deposit = st.number_input("New Balance", min_value=0, step=100)
            
            submit_button = st.form_submit_button("Modify Account")
            
            if submit_button:
                if accNo and name and deposit >= 0:
                    success, message = bank.modifyAccount(accNo, name, accType, deposit)
                    if success:
                        st.markdown(f"""
                        <div class="success-card">
                            <h3>✅ {message}</h3>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="warning-card">
                            <h3>❌ {message}</h3>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.error("Please fill all fields correctly")
    
    # Delete Account
    elif page == "🗑️ Delete Account":
        st.markdown("""
        <div class="feature-card fade-in">
            <h2>🗑️ Delete Account</h2>
        </div>
        """, unsafe_allow_html=True)
        
        accNo = st.number_input("Enter Account Number to Delete", min_value=1000, step=1)
        
        if st.button("Delete Account", type="primary"):
            if accNo:
                success, message = bank.deleteAccount(accNo)
                if success:
                    st.markdown(f"""
                    <div class="success-card">
                        <h3>✅ {message}</h3>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="warning-card">
                        <h3>❌ {message}</h3>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.error("Please enter account number")
    
    # Analytics
    elif page == "📈 Analytics":
        st.markdown("""
        <div class="feature-card fade-in">
            <h2>📈 Banking Analytics</h2>
        </div>
        """, unsafe_allow_html=True)
        
        accounts = bank.getAllAccounts()
        
        if accounts:
            # Account type distribution
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 📊 Account Type Distribution")
                type_counts = pd.DataFrame([
                    {'Type': 'Savings', 'Count': len([acc for acc in accounts if acc.type == 'S'])},
                    {'Type': 'Current', 'Count': len([acc for acc in accounts if acc.type == 'C'])}
                ])
                
                fig = px.pie(type_counts, values='Count', names='Type', 
                           color_discrete_sequence=['#667eea', '#764ba2'])
                fig.update_layout(height=400)
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("### 💰 Balance Distribution")
                balances = [acc.deposit for acc in accounts]
                fig = px.histogram(x=balances, nbins=10, 
                                 color_discrete_sequence=['#667eea'],
                                 labels={'x': 'Balance (₹)', 'y': 'Number of Accounts'})
                fig.update_layout(height=400)
                st.plotly_chart(fig, use_container_width=True)
            
            # Top accounts by balance
            st.markdown("### 🏆 Top 5 Accounts by Balance")
            top_accounts = sorted(accounts, key=lambda x: x.deposit, reverse=True)[:5]
            
            fig = px.bar(
                x=[acc.name for acc in top_accounts],
                y=[acc.deposit for acc in top_accounts],
                color=[acc.deposit for acc in top_accounts],
                color_continuous_scale='viridis',
                labels={'x': 'Account Holder', 'y': 'Balance (₹)', 'color': 'Balance'}
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
            
            # Account creation timeline
            st.markdown("### 📅 Account Creation Timeline")
            creation_dates = [acc.created_date.date() for acc in accounts]
            date_counts = pd.DataFrame(creation_dates, columns=['Date']).value_counts().reset_index()
            date_counts.columns = ['Date', 'Count']
            date_counts = date_counts.sort_values('Date')
            
            fig = px.line(date_counts, x='Date', y='Count', 
                         color_discrete_sequence=['#667eea'],
                         labels={'Date': 'Date', 'Count': 'New Accounts'})
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data available for analytics")

if __name__ == "__main__":
    main() 