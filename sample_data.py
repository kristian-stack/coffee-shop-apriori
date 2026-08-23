import pandas as pd
import numpy as np
import io

def generate_sample_coffee_data(n_transactions=500, random_state=42):
    """
    Generates realistic Coffee Shop transaction data with pipe-separated (|) product_detail strings.
    """
    np.random.seed(random_state)
    
    # Common menu items categorized
    coffees = ["Espresso", "Americano", "Caffe Latte", "Cappuccino", "Caramel Macchiato", "Mocha", "Cold Brew", "Hazelnut Latte"]
    non_coffees = ["Matcha Latte", "Ice Chocolate", "Earl Grey Tea", "Peach Ice Tea", "Lemon Tea"]
    pastries = ["Croissant", "Chocolate Muffin", "Cinnamon Roll", "Almond Croissant", "Cheese Danish", "Brownie"]
    snacks = ["French Fries", "Potato Wedges", "Garlic Bread", "Club Sandwich", "Waffle"]
    
    # Frequency weights for single item selection
    all_items = coffees + non_coffees + pastries + snacks
    
    transactions = []
    
    # Define strong association rules intentionally so Apriori finds clear patterns
    # 1. Caffe Latte -> Croissant
    # 2. Espresso -> Chocolate Muffin
    # 3. Caramel Macchiato -> Cinnamon Roll
    # 4. Matcha Latte -> Almond Croissant
    # 5. Cold Brew -> Potato Wedges
    # 6. Caffe Latte + Croissant -> Brownie
    
    for _ in range(n_transactions):
        t_type = np.random.choice(["latte_combo", "espresso_combo", "caramel_combo", "matcha_combo", "cold_brew_combo", "random"], 
                                  p=[0.25, 0.20, 0.15, 0.15, 0.15, 0.10])
        items = set()
        
        if t_type == "latte_combo":
            items.add("Caffe Latte")
            if np.random.rand() < 0.85:
                items.add("Croissant")
            if np.random.rand() < 0.45:
                items.add("Brownie")
            if np.random.rand() < 0.25:
                items.add("Americano")
                
        elif t_type == "espresso_combo":
            items.add("Espresso")
            if np.random.rand() < 0.80:
                items.add("Chocolate Muffin")
            if np.random.rand() < 0.30:
                items.add("Garlic Bread")
                
        elif t_type == "caramel_combo":
            items.add("Caramel Macchiato")
            if np.random.rand() < 0.75:
                items.add("Cinnamon Roll")
            if np.random.rand() < 0.35:
                items.add("Cheese Danish")
                
        elif t_type == "matcha_combo":
            items.add("Matcha Latte")
            if np.random.rand() < 0.70:
                items.add("Almond Croissant")
            if np.random.rand() < 0.30:
                items.add("Ice Chocolate")
                
        elif t_type == "cold_brew_combo":
            items.add("Cold Brew")
            if np.random.rand() < 0.65:
                items.add("Potato Wedges")
            if np.random.rand() < 0.40:
                items.add("French Fries")
                
        else: # random purchase
            k = np.random.randint(1, 4)
            chosen = np.random.choice(all_items, size=k, replace=False)
            for c in chosen:
                items.add(c)
                
        # String representation pipe separated
        product_detail = " | ".join(sorted(list(items)))
        transactions.append(product_detail)
        
    df = pd.DataFrame({"product_detail": transactions})
    return df

def get_sample_excel_bytes():
    """Generates Excel file bytes for user download"""
    df = generate_sample_coffee_data()
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Transactions")
    return output.getvalue()
