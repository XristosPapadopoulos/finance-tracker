import pandas as pd
import numpy as np

def process_unit(file_path):
    df = pd.read_csv(file_path)
    df['Date'] = pd.to_datetime(df['Date'])
    df['Amount'] = pd.to_numeric(df['Amount'])

    stats = df.groupby('Category')['Amount'].agg(['sum','mean','count']).reset_index()
    stats.columns = ['Category','Total_Amount','Average_Amount','Count']

    #print(stats)
    stats['Total_Amount'] = np.round(stats['Total_Amount'],2)
    stats['Average_Amount'] = np.round(stats['Average_Amount'],2)
    total_expenses = np.sum(df['Amount'])
    avg_expenses = np.mean(df['Amount'])
    total_expenses = np.round(total_expenses,2)
    avg_expenses = np.round(avg_expenses,2)
    Dict = {
        "total_expenses": float(total_expenses),
        "avg_expense_per_transaction": float(avg_expenses),
        "categories_summary": stats.to_dict(orient='records')
    }
    return Dict

if __name__=="__main__":
    process_unit("sample_expenses.csv")