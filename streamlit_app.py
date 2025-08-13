import streamlit as st
import pickle
import os
import pathlib
import pandas as pd
import plotly.express as px
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="🏦 Bank Management System",
    page_icon="🏦",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    :root {
        --gradient-header: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        --gradient-dashboard: linear-gradient(135deg, #8E2DE2 0%, #4A00E0 100%);
        --gradient-form: linear-gradient(135deg, #00c6ff 0%, #0072ff 100%);
        --gradient-success: linear-gradient(135deg, #00b09b 0%, #96c93d 100%);
        --gradient-warning: linear-gradient(135deg, #f7971e 0%, #ffd200 100%);
        --gradient-info: linear-gradient(135deg, #136a8a 0%, #267871 100%);
        --gradient-analytics: linear-gradient(135deg, #ff512f 0%, #dd2476 100%);
        --gradient-metric: linear-gradient(135deg, #232526 0%, #414345 100%);
        --btn-gradient: linear-gradient(135deg, #141E30 0%, #243B55 100%);
    }

    .main-header {
        background: var(--gradient-header);
        padding: 2rem;
        border-radius: 16px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.25);
        border: 1px solid rgba(255,255,255,0.12);
    }
    
    .feature-card {
        padding: 1.5rem;
        border-radius: 16px;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 8px 24px rgba(0,0,0,0.18);
        border: 1px solid rgba(255,255,255,0.12);
    }
    .gradient-dashboard { background: var(--gradient-dashboard); }
    .gradient-form { background: var(--gradient-form); }
    .gradient-analytics { background: var(--gradient-analytics); }
    
    .success-card {
        background: var(--gradient-success);
        padding: 1.5rem;
        border-radius: 16px;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 8px 24px rgba(0,0,0,0.18);
        border: 1px solid rgba(255,255,255,0.12);
    }

    .warning-card {
        background: var(--gradient-warning);
        padding: 1.5rem;
        border-radius: 16px;
        color: #1b1b1b;
        margin: 1rem 0;
        box-shadow: 0 8px 24px rgba(0,0,0,0.18);
        border: 1px solid rgba(255,255,255,0.12);
    }

    .info-card {
        background: var(--gradient-info);
        padding: 1.5rem;
        border-radius: 16px;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 8px 24px rgba(0,0,0,0.18);
        border: 1px solid rgba(255,255,255,0.12);
    }
    
    .metric-container {
        background: var(--gradient-metric);
        padding: 1rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        border: 1px solid rgba(255,255,255,0.15);
        box-shadow: 0 6px 20px rgba(0,0,0,0.15);
    }

    .stButton > button {
        background: var(--btn-gradient);
        color: #fff;
        border: none;
        padding: 0.6rem 1.25rem;
        border-radius: 999px;
        font-weight: 600;
        box-shadow: 0 6px 16px rgba(0,0,0,0.2);
        transition: transform 0.15s ease, box-shadow 0.2s ease;
    }
    .stButton > button:hover { transform: translateY(-2px); box-shadow: 0 10px 24px rgba(0,0,0,0.25);}    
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

class BankManagementSystem:
    def __init__(self):
        self.data_file = "accounts.data"
        # Cleanup any stale temp file from previous runs
        try:
            if os.path.exists('newaccounts.data'):
                os.remove('newaccounts.data')
        except Exception:
            pass
    
    def _normalize_account(self, account):
        """Ensure older pickled Account objects have new attributes used by the UI."""
        try:
            if not hasattr(account, 'created_date') or account.created_date is None:
                account.created_date = datetime.now()
        except Exception:
            pass
        try:
            if not hasattr(account, 'transactions') or account.transactions is None:
                account.transactions = []
        except Exception:
            pass
        return account
    
    def writeAccountsFile(self, account):
        file = pathlib.Path(self.data_file)
        accounts = []
        if file.exists():
            try:
                with open(self.data_file, 'rb') as infile:
                    accounts = pickle.load(infile)
            except Exception:
                accounts = []
        accounts.append(account)

        tmp_path = f"{self.data_file}.tmp"
        with open(tmp_path, 'wb') as outfile:
            pickle.dump(accounts, outfile)
        # Atomic replace to avoid FileExistsError on Windows
        os.replace(tmp_path, self.data_file)
    
    def readAccountsFile(self):
        file = pathlib.Path(self.data_file)
        if file.exists():
            infile = open(self.data_file, 'rb')
            mylist = pickle.load(infile)
            infile.close()
            # Normalize legacy objects to ensure required attributes exist
            try:
                for idx, acc in enumerate(mylist):
                    mylist[idx] = self._normalize_account(acc)
            except Exception:
                pass
            return mylist
        return []
    
    def createAccount(self, accNo, name, accType, deposit):
        if accType == 'S' and deposit < 500:
            return False, "Minimum deposit for Savings account is ₹500"
        elif accType == 'C' and deposit < 1000:
            return False, "Minimum deposit for Current account is ₹1000"
        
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
    
    def deleteAccount(self, accNo: int):
        """Remove an account by account number."""
        accounts = self.readAccountsFile()
        new_accounts = [acc for acc in accounts if getattr(acc, 'accNo', None) != accNo]
        if len(new_accounts) == len(accounts):
            return False, "Account not found"
        self.updateAccountsFile(new_accounts)
        return True, "Account deleted successfully!"
    
    def updateAccountsFile(self, accounts):
        tmp_path = f"{self.data_file}.tmp"
        with open(tmp_path, 'wb') as outfile:
            pickle.dump(accounts, outfile)
        # Atomic replace to avoid FileExistsError on Windows
        os.replace(tmp_path, self.data_file)

def main():
    bank = BankManagementSystem()
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🏦 Advanced Bank Management System</h1>
        <p>Modern Banking Solutions with Real-Time Analytics</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.markdown("## 📋 Navigation")
    
    page = st.sidebar.selectbox(
        "Choose an option:",
        ["🏠 Dashboard", "➕ New Account", "💰 Deposit", "💸 Withdraw", "💳 Balance Enquiry", 
         "📊 All Accounts", "🗑️ Delete Account", "📈 Analytics"]
    )
    
    # Dashboard
    if page == "🏠 Dashboard":
        st.markdown("""
        <div class="feature-card gradient-dashboard">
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
                for acc in accounts[-5:]
            ])
            st.dataframe(df, use_container_width=True)
    
    # New Account
    elif page == "➕ New Account":
        st.markdown("""
        <div class="feature-card gradient-form">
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
                        st.error(message)
                else:
                    st.error("Please fill all fields correctly")
    
    # Deposit
    elif page == "💰 Deposit":
        st.markdown("""
        <div class="feature-card gradient-form">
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
                        
                        _, balance = bank.getBalance(accNo)
                        st.info(f"Updated Balance: ₹{balance:,}")
                    else:
                        st.error(message)
                else:
                    st.error("Please enter valid account number and amount")
    
    # Withdraw
    elif page == "💸 Withdraw":
        st.markdown("""
        <div class="feature-card gradient-form">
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
                        
                        _, balance = bank.getBalance(accNo)
                        st.info(f"Updated Balance: ₹{balance:,}")
                    else:
                        st.error(message)
                else:
                    st.error("Please enter valid account number and amount")
    
    # Balance Enquiry
    elif page == "💳 Balance Enquiry":
        st.markdown("""
        <div class="feature-card gradient-form">
            <h2>💳 Balance Enquiry</h2>
        </div>
        """, unsafe_allow_html=True)
        
        accNo = st.number_input("Enter Account Number", min_value=1000, step=1)
        
        if st.button("Check Balance"):
            if accNo:
                success, balance = bank.getBalance(accNo)
                if success:
                    st.markdown(f"""
                    <div class="success-card">
                        <h3>💰 Account Balance</h3>
                        <h2 style="font-size: 2.5rem;">₹{balance:,}</h2>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error("Account not found")
            else:
                st.error("Please enter account number")
    
    # All Accounts
    elif page == "📊 All Accounts":
        st.markdown("""
        <div class="feature-card gradient-dashboard">
            <h2>📊 All Account Holders</h2>
        </div>
        """, unsafe_allow_html=True)
        
        accounts = bank.getAllAccounts()
        
        if accounts:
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
            
            st.dataframe(
                df.assign(Balance=df['Balance'].apply(lambda x: f"₹{x:,}")),
                use_container_width=True
            )
            
            csv = df.to_csv(index=False)
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name="bank_accounts.csv",
                mime="text/csv"
            )
        else:
            st.info("No accounts found")

    # Delete Account
    elif page == "🗑️ Delete Account":
        st.markdown("""
        <div class="feature-card gradient-form">
            <h2>🗑️ Delete Account</h2>
        </div>
        """, unsafe_allow_html=True)
        
        accNo = st.number_input("Enter Account Number to Delete", min_value=0, step=1)
        confirm = st.checkbox("I confirm that I want to permanently delete this account")
        
        if st.button("Delete Account"):
            if not accNo:
                st.error("Please enter a valid account number")
            elif not confirm:
                st.warning("Please confirm deletion by checking the box")
            else:
                success, message = bank.deleteAccount(accNo)
                if success:
                    st.markdown(f"""
                    <div class="success-card">
                        <h3>✅ {message}</h3>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error(message)
    
    # Analytics
    elif page == "📈 Analytics":
        st.markdown("""
        <div class="feature-card gradient-analytics">
            <h2>📈 Banking Analytics</h2>
        </div>
        """, unsafe_allow_html=True)
        
        accounts = bank.getAllAccounts()
        
        if accounts:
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
        else:
            st.info("No data available for analytics")

if __name__ == "__main__":
    main() 