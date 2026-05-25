from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, classification_report


class TrainModel:
    def __init__(self, df):
        self.df = df
        self.Xtrain=None
        self.Ytrain= None
        self.Xtest=None
        self.Ytest= None
        self.model=None
        self.Ypred=None
        self.SplitData()
        self.TrainingData()
        self.PredictData()
        
    def SplitData(self):
        print(self.df)
        X = self.df.drop(columns=["Churn"]) #every col except churn
        Y = self.df["Churn"] #churn col
        self.Xtrain, self.Xtest, self.Ytrain, self.Ytest = train_test_split(X, Y,test_size=0.2, random_state=42)
        print(f"Training samples: {len(self.Xtrain)}")
        print(f"Testing samples:  {len(self.Xtest)}")
        
    def TrainingData(self):
        
        self.model = LogisticRegression(max_iter=1000)
        self.model.fit(self.Xtrain, self.Ytrain)
        
    def PredictData(self):
        
        self.Ypred = self.model.predict(self.Xtest)
        print("Model score is: ",self.model.score(self.Xtest,self.Ytest))
        print("Confusion Matrix: ", confusion_matrix(self.Ytest, self.Ypred))
        print("Classification Report: ", classification_report(self.Ytest, self.Ypred))