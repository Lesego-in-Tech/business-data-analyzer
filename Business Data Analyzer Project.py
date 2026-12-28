#main.py – Running the entire program


import pandas as pd
import matplotlib.pyplot as plt

    
def main():
    # cleaning data
    dataframe = clean_data()

    # Perform analysis
    analyze_data(dataframe)

    # Generate visualizations
    visualize_data(dataframe)

    print("\nThank you!")


#Major Functions
    
def clean_data():
    #Display dataset information
    dataframe = inspect_data()

    #Identify missing values
    check_missing_values(dataframe)

    #Identify duplicate records
    check_duplicates(dataframe)

    #Handle missing values and duplicates
    clean_dataframe = clean_data_(dataframe)
    print("\nDuplicates after cleaning:", clean_dataframe.duplicated().sum())
    print(f"\nDisplay of dataset information without duplicate and unknowns:\n{clean_dataframe}")
    return clean_dataframe


def analyze_data(dataframe):
    revenue = calculate_revenue(dataframe)
    cost = calculate_cost(dataframe)
    profit = calculate_profit(dataframe, revenue, cost)
    print(f"\nDataset with profit, total cost and revenue included:\n{dataframe}")
    calculate_kpis(revenue, cost, profit, dataframe)
    top_products(dataframe)
    sales_by_category(dataframe)
    sales_by_region(dataframe)


def visualize_data(dataframe):
    Top_Products(dataframe)
    Sales_by_Category(dataframe)
    Sales_by_Region(dataframe)


#Minor Functions

def inspect_data():
    dataframe = pd.read_csv("sales_data.csv")
    print("Display of dataset information:\n", dataframe)
    return dataframe


def check_missing_values(dataframe):
    df = dataframe.isnull().sum()
    print("\nMissing values of dataset:\n", df)


def check_duplicates(dataframe):
    df = dataframe.duplicated().sum()
    print("\nDuplicate records of dataset: ", df)


def clean_data_(dataframe):
    dataframe = dataframe.drop_duplicates()
    dataframe["Region"] = dataframe["Region"].fillna("Unknown")
    dataframe["Unit_Cost"] = dataframe["Unit_Cost"].fillna(0)
    return dataframe



def calculate_revenue(dataframe):
    dataframe['Revenue'] = dataframe['Unit_Price'] * dataframe['Quantity']
    return dataframe['Revenue']


def calculate_cost(dataframe):
    dataframe['Total_cost'] = dataframe['Quantity'] * dataframe['Unit_Cost']
    return dataframe['Total_cost']


def calculate_profit(dataframe, revenue, cost):
    dataframe['Profit'] = revenue - cost
    return dataframe['Profit']


def calculate_kpis(revenue, cost, profit, dataframe):
    print("\nSum of all:")
    print(f"\tRevenue: R{revenue.sum():.2f}")
    print(f"\tTotal_cost: R{cost.sum():.2f}")
    print(f"\tProfit: R{profit.sum():.2f}")
    quantity = dataframe["Quantity"].sum()
    print(f"\tQuantity: {quantity}")
    print("\nAverage of:")
    print(f"\tRevenue: {revenue.mean():.2f}")
    print(f"\tCost: {cost.mean():.2f}")
    print(f"\tProfit: {profit.mean():.2f}")


def top_products(dataframe):
    df = dataframe.groupby("Product")["Revenue"].sum()
    d = df.sort_values(ascending=False)
    print("\nTop 5 Products by Revenue:")
    print(d.head(5))
    return d.head(5)


def sales_by_category(dataframe):
    print("\nSales by Category:")
    df = dataframe.groupby("Category")["Revenue"].sum()
    d = df.sort_values(ascending=False)
    print(d.head(5))
    return d.head(5)


def sales_by_region(dataframe):
    print("\nSales by Region:")
    df = dataframe.groupby("Region")["Revenue"].sum()
    d = df.sort_values(ascending=False)
    print(d.head(5))
    return d.head(5)


def Top_Products(dataframe):
    option = input("\nDo you see the top 5 products charts(y/n): ").lower()
    if option == "y":
        d = top_products(dataframe)

        plt.bar(d.index, d.values)
        plt.title("Top 5 Products by Revenue")
        plt.xlabel("Products")
        plt.ylabel("Revenue (R)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()



def Sales_by_Category(dataframe):
    option = input("\nDo you see the sales by category charts(y/n): ").lower()
    if option == "y":
        d = sales_by_category(dataframe)

        plt.bar(d.index, d.values)
        plt.title("Sales by Category")
        plt.xlabel("Category")
        plt.ylabel("Revenue (R)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()


def Sales_by_Region(dataframe):

    option = input("\nDo you see the sales by region charts(y/n): ").lower()
    if option == "y":
        d = sales_by_region(dataframe)

        plt.bar(d.index, d.values)
        plt.title("Sales by Region")
        plt.xlabel("Region")
        plt.ylabel("Revenue (R)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
        

if __name__ == "__main__":
    main()
