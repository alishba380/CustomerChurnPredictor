import TrainModel
import CleanData
import Database

def main():
    cleaned = CleanData.CleanData("WA_Fn-UseC_-Telco-Customer-Churn.csv")
    TrainModel.TrainModel(cleaned.df)
    Database.Database(cleaned.df)

if __name__ == "__main__":
    main()