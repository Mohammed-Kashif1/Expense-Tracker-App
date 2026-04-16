import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# App Configuration
st.set_page_config(page_title="Personal Finance Dashboard", layout="wide")
st.title("💸 Expense Tracker App")

# Load Dataset
@st.cache_data
def load_data():
    try:
        # Load the single transactions file
        df = pd.read_csv('data/transactions.csv')
        df['Date'] = pd.to_datetime(df['Date'])
        # Extract Month-Year for time series analysis
        df['Month'] = df['Date'].dt.to_period('M').astype(str)
        return df
    except FileNotFoundError:
        st.error("⚠️ Data file not found. Please run your generator script first to create data/transactions.csv.")
        return None

# Load the data
df = load_data()

if df is not None:
    
    # Split the data into Income and Expenses based on the 'Type' column
    df_exp = df[df['Type'] == 'Expense']
    df_inc = df[df['Type'] == 'Income']
    
    # Create 3 Tabs for a professional layout
    tab1, tab2, tab3 = st.tabs(["📊 Financial Overview", "📉 Expense Analysis", "📈 Income Analysis"])
    
    # ==========================================
    # TAB 1: FINANCIAL OVERVIEW (Cashflow)
    # ==========================================
    with tab1:
        st.header("Overall Financial Health")
        
        # Calculate Key Metrics
        total_income = df_inc['Amount'].sum()
        total_expense = df_exp['Amount'].sum()
        net_savings = total_income - total_expense
        savings_rate = (net_savings / total_income) * 100 if total_income > 0 else 0
        
        # Display Top Level Metrics
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Income", f"${total_income:,.2f}")
        col2.metric("Total Expenses", f"${total_expense:,.2f}")
        col3.metric("Net Savings", f"${net_savings:,.2f}", delta=float(net_savings))
        col4.metric("Savings Rate", f"{savings_rate:.1f}%")
        
        st.markdown("---")
        
        # Cashflow Bar Chart (Income vs Expense per month)
        st.subheader("Monthly Cashflow: Income vs. Expenses")
        
        # Group by month and merge
        monthly_inc = df_inc.groupby('Month')['Amount'].sum().reset_index().rename(columns={'Amount': 'Income'})
        monthly_exp = df_exp.groupby('Month')['Amount'].sum().reset_index().rename(columns={'Amount': 'Expense'})
        cashflow = pd.merge(monthly_inc, monthly_exp, on='Month', how='outer').fillna(0).sort_values('Month')
        
        # Plotting the grouped bar chart
        fig, ax = plt.subplots(figsize=(10, 4))
        x = np.arange(len(cashflow['Month']))
        width = 0.20
        
        ax.bar(x - width/2, cashflow['Income'], width, label='Income', color='#2ecc71')
        ax.bar(x + width/2, cashflow['Expense'], width, label='Expense', color='#e74c3c')
        
        ax.set_xticks(x)
        ax.set_xticklabels(cashflow['Month'])
        ax.legend()
        ax.set_ylabel("Amount ($)")
        st.pyplot(fig)

    # ==========================================
    # TAB 2: EXPENSE ANALYSIS
    # ==========================================
    with tab2:
        st.header("Where is your money going?")
        
        # Interactive Filter
        exp_categories = st.multiselect("Filter Expense Categories", df_exp['Category'].unique(), default=df_exp['Category'].unique())
        filtered_exp = df_exp[df_exp['Category'].isin(exp_categories)]
        
        col_chart1, col_chart2 = st.columns(2)
        
        with col_chart1:
            st.subheader("Spending by Category")
            category_spent = filtered_exp.groupby('Category')['Amount'].sum().reset_index()
            fig_exp, ax_exp = plt.subplots(figsize=(8, 5))
            sns.barplot(data=category_spent, x='Amount', y='Category', palette='rocket', ax=ax_exp)
            ax_exp.set_xlabel("Total Amount ($)")
            st.pyplot(fig_exp)
            
        with col_chart2:
            st.subheader("Expense Trend")
            monthly_spent = filtered_exp.groupby('Month')['Amount'].sum().reset_index()
            fig_trend, ax_trend = plt.subplots(figsize=(8, 5))
            sns.lineplot(data=monthly_spent, x='Month', y='Amount', marker='o', color='#e74c3c', ax=ax_trend)
            plt.xticks(rotation=45)
            ax_trend.set_ylabel("Total Amount ($)")
            st.pyplot(fig_trend)

        st.markdown("---")
        st.subheader("Recent Expenses")
        # Display the raw dataframe, dropping the 'Type' column since we know they are all expenses
        st.dataframe(filtered_exp.drop(columns=['Type']).sort_values(by='Date', ascending=False).head(10), use_container_width=True)

    # ==========================================
    # TAB 3: INCOME ANALYSIS
    # ==========================================
    with tab3:
        st.header("Where is your money coming from?")
        
        # Interactive Filter
        inc_categories = st.multiselect("Filter Income Sources", df_inc['Category'].unique(), default=df_inc['Category'].unique())
        filtered_inc = df_inc[df_inc['Category'].isin(inc_categories)]
        
        col_inc1, col_inc2 = st.columns(2)
        
        with col_inc1:
            st.subheader("Income by Source")
            source_earned = filtered_inc.groupby('Category')['Amount'].sum().reset_index()
            
            # Use a pie chart for income distribution
            fig_pie, ax_pie = plt.subplots(figsize=(6, 6))
            ax_pie.pie(source_earned['Amount'], labels=source_earned['Category'], autopct='%1.1f%%', startangle=90, colors=sns.color_palette("crest"))
            ax_pie.axis('equal') 
            st.pyplot(fig_pie)
            
        with col_inc2:
            st.subheader("Income Trend")
            monthly_earned = filtered_inc.groupby('Month')['Amount'].sum().reset_index()
            fig_inc_trend, ax_inc_trend = plt.subplots(figsize=(8, 5))
            sns.lineplot(data=monthly_earned, x='Month', y='Amount', marker='s', color='#2ecc71', ax=ax_inc_trend)
            plt.xticks(rotation=45)
            ax_inc_trend.set_ylabel("Total Amount ($)")
            st.pyplot(fig_inc_trend)

        st.markdown("---")
        st.subheader("Recent Income")
        # Display the raw dataframe, dropping the 'Type' column since we know they are all income
        st.dataframe(filtered_inc.drop(columns=['Type']).sort_values(by='Date', ascending=False).head(10), use_container_width=True)