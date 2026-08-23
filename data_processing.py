import pandas as pd
import numpy as np
import streamlit as st
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

@st.cache_data
def load_excel_data(uploaded_file):
    """Reads Excel file uploaded by user"""
    df = pd.read_excel(uploaded_file)
    return df

def clean_transactions(df, column_name="product_detail"):
    """
    Cleans raw DataFrame and splits string product_detail by pipe '|' into list of product strings per transaction.
    """
    if column_name not in df.columns:
        raise ValueError(f"Kolom '{column_name}' tidak ditemukan dalam file dataset!")
    
    # Drop missing values in target column
    df_clean = df.dropna(subset=[column_name]).copy()
    
    # Split by pipe '|', strip whitespace, filter out empty strings
    transactions = []
    for item_str in df_clean[column_name]:
        if isinstance(item_str, str):
            items = [i.strip() for i in item_str.split("|") if i.strip()]
            if items:
                transactions.append(items)
                
    return df_clean, transactions

@st.cache_data
def get_basket_df(transactions):
    """
    Performs One-Hot Encoding using mlxtend TransactionEncoder.
    Returns basket DataFrame with True/False values per product.
    """
    te = TransactionEncoder()
    te_ary = te.fit(transactions).transform(transactions)
    basket_df = pd.DataFrame(te_ary, columns=te.columns_)
    return basket_df

def get_product_frequency(basket_df):
    """
    Calculates overall product frequency and occurrence percentage across all transactions.
    """
    freq_series = basket_df.sum().sort_values(ascending=False)
    total_tx = len(basket_df)
    
    freq_df = pd.DataFrame({
        'Product': freq_series.index,
        'Frequency': freq_series.values,
        'Percentage': (freq_series.values / total_tx) * 100
    })
    return freq_df

@st.cache_data
def compute_frequent_itemsets(basket_df, min_support):
    """
    Executes Apriori algorithm from mlxtend.frequent_patterns.
    Returns frequent itemsets sorted by support descending with length column.
    """
    if basket_df.empty:
        return pd.DataFrame(columns=['support', 'itemsets', 'length'])
        
    itemsets = apriori(basket_df, min_support=min_support, use_colnames=True)
    if itemsets.empty:
        return itemsets
        
    itemsets['length'] = itemsets['itemsets'].apply(lambda x: len(x))
    itemsets = itemsets.sort_values(by='support', ascending=False).reset_index(drop=True)
    return itemsets

@st.cache_data
def compute_association_rules(frequent_itemsets, min_confidence, min_lift=1.0):
    """
    Generates association rules using mlxtend association_rules sorted by lift descending.
    """
    if frequent_itemsets.empty or len(frequent_itemsets) < 2:
        return pd.DataFrame()
        
    rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=min_confidence)
    if rules.empty:
        return rules
        
    # Filter by minimum lift
    rules = rules[rules['lift'] >= min_lift]
    
    # Sort by highest lift
    rules = rules.sort_values(by='lift', ascending=False).reset_index(drop=True)
    
    # Create formatted strings for UI display
    rules['antecedents_str'] = rules['antecedents'].apply(lambda x: ", ".join(list(x)))
    rules['consequents_str'] = rules['consequents'].apply(lambda x: ", ".join(list(x)))
    rules['rule_label'] = rules['antecedents_str'] + " → " + rules['consequents_str']
    
    return rules
