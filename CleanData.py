import pandas as pd

class CleanData:
    def __init__(self, filename):
        self.file_name = filename
        self.df = None
        self.binary_columns=[]
        
        self.load_dataset()
        self.correcting_data()
        self.data_encoding()
        self.EDA()
       
        
    def load_dataset(self):

        # Read CSV
        self.df = pd.read_csv(self.file_name)

        # Collecting dataset info
        rows, cols = self.df.shape
        
        
    def correcting_data(self):
            self.df["TotalCharges"] = pd.to_numeric(self.df["TotalCharges"], errors="coerce")
           
            # Replace missing values with 0 permanently
            self.df["TotalCharges"] = self.df["TotalCharges"].fillna(0)

            # removing unnecesary columns
            self.df.drop(columns=["customerID"], inplace=True)
            pd.options.display.max_columns = 20 


    def data_encoding(self):
        
        '''encoding categorical data'''
        
        self.binary_columns = ["Partner", "Dependents", "PhoneService","PaperlessBilling","Churn"]
        for column in self.binary_columns:

            # Replace Yes with 1 and No with 0
            self.df[column] = self.df[column].map({
                "Yes": 1,
                "No": 0
            })

        # Encode gender separately
        self.df["gender"] = self.df["gender"].map({
            "Male": 1,
            "Female": 0
        })

      
        self.df = pd.get_dummies(self.df, drop_first=True, dtype=int)

    def EDA(self):
        print(self.df["Churn"].value_counts())
        # Calculate correlation between all columns and Churn
        correlation = self.df.corr()["Churn"]

