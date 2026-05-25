import sqlite3
import pandas as pd

class Database:
    def __init__(self, df):
        self.df=df
        self.connect= None
        self.CreateDatabase()
        self.query()
        self.CloseDatabase()
    
    def CreateDatabase(self):
        self.connect= sqlite3.connect("CustomersChurn.db")
        self.df.to_sql("Customers", self.connect, if_exists="replace", index=False)
        print(f"Uploaded {len(self.df)} rows to database!")
        
    def query(self):
        query= "select TotalCharges from Customers where Churn=1; "
        print(pd.read_sql(query, self.connect))
        
    def CloseDatabase(self):
        self.connect.close()