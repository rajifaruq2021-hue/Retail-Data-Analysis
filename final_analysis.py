# ======================================================================
# COMPLETE SCRIPT FOR "ONLINE RETAIL" ANALYSIS 
# ======================================================================

# First, we import the tools we installed.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("--- Step 1: Tools are ready. Starting the script. ---")

file_path = r"/storage/emulated/0/Download/online+retail/Online Retail.xlsx"


# This big "try...except" block is a safety net. If anything goes
# wrong, it will print a helpful error instead of just crashing.
try:
    # We tell pandas to use the address to go pick up the Excel file.
    # This step might be slow because the file is big.
    print(f"--- Step 2: Trying to load the file from: {file_path} ---")
    df = pd.read_excel(file_path)
    print(">>> Success! File has been loaded into memory.")

    # Now we clean the messy data.
    print("\n--- Step 3: Cleaning the data... ---")
    
    # Remove cancelled orders (where Quantity is negative).
    df = df[df['Quantity'] > 0]
    
    # Remove rows where we don't know who the customer is.
    df.dropna(subset=['CustomerID'], inplace=True)
    
    # Create our 'Revenue' column (Price x Quantity).
    df['Revenue'] = df['Quantity'] * df['UnitPrice']
    
    # Make sure the 'InvoiceDate' column is treated as a calendar date.
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    
    print(">>> Success! Data is now clean and ready for analysis.")

    # --- Analysis & Chart 1: Sales Over Time ---
    print("\n--- Step 4: Analyzing Monthly Sales and creating Line Chart... ---")
    monthly_revenue = df.set_index('InvoiceDate').resample('M')['Revenue'].sum()
    plt.figure(figsize=(12, 6))
    monthly_revenue.plot(kind='line')
    plt.title('Total Monthly Revenue')
    plt.xlabel('Month')
    plt.ylabel('Total Revenue (£)')
    plt.tight_layout() # Makes sure labels don't get cut off.
    plt.savefig('chart1_monthly_revenue.png') # Save the chart as an image
    plt.close() # Close the chart to save phone memory
    print(">>> Success! Saved 'chart1_monthly_revenue.png'")

    # --- Analysis & Chart 2: Top 10 Countries ---
    print("\n--- Step 5: Analyzing Top Countries and creating Bar Chart... ---")
    revenue_by_country = df.groupby('Country')['Revenue'].sum().sort_values(ascending=False)
    plt.figure(figsize=(12, 6))
    revenue_by_country.head(10).plot(kind='bar', color='green')
    plt.title('Top 10 Countries by Total Revenue')
    plt.xlabel('Country')
    plt.ylabel('Total Revenue (£)')
    plt.xticks(rotation=45) # Tilt the country names to read them easily
    plt.tight_layout()
    plt.savefig('chart2_top_countries.png')
    plt.close()
    print(">>> Success! Saved 'chart2_top_countries.png'")
    
    print("\n\n*** SCRIPT FINISHED SUCCESSFULLY! ***")
    
except FileNotFoundError:
    print("\n\n*** ERROR: FILE NOT FOUND! ***")
    print(f"I looked for the file at this exact address:\n{file_path}")
    print("Please go back to Step 3 and make sure the address is copied perfectly.")

except Exception as e:
    print(f"\n\n*** AN UNEXPECTED ERROR HAPPENED: {e} ***")
    print("Something else went wrong. Please double-check the file or your setup.")