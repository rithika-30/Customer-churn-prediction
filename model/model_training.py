import pandas as pd
from sklearn import pipeline
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import accuracy_score,precision_score,recall_score,confusion_matrix
import joblib
import os

#Load the data set
df=pd.read_csv('../data/WA_Fn-UseC_-Telco-Customer-Churn.csv',header=0)

#Preprocess the data
df=df.drop('customerID',axis=1)
df['TotalCharges']=pd.to_numeric(df['TotalCharges'],errors='coerce')
df['TotalCharges']=df['TotalCharges'].fillna(df['TotalCharges'].median())


#Encode target variable
y=df['Churn']=(df['Churn']=='Yes').astype(int)
x=df.drop('Churn',axis=1)

categorical_col=x.select_dtypes(include=['object','string','category']).columns
numerical_col=x.select_dtypes(include=['int64','float64']).columns

preprocessor=ColumnTransformer(
    transformers=[
        ("cat",OneHotEncoder(handle_unknown='ignore'),categorical_col),
        ("num","passthrough",numerical_col)
    ]
)
#Pipeline
pipeline=Pipeline(
    steps=[
        ("preprocessor",preprocessor),
        ("model",RandomForestClassifier(n_estimators=100,random_state=42))
    ]
)
#Split the data into training and testing sets
print(x.columns)
print(x.dtypes)

X_train,X_test,Y_train,Y_test=train_test_split(x,y,test_size=0.2,random_state=42,stratify=y)

#Train a random forest classifier
pipeline.fit(X_train,Y_train)


#Evaluate
Y_pred=pipeline.predict(X_test)
print("Accuracy:",accuracy_score(Y_test,Y_pred)) #Accuracy = (Correct predictions / Total predictions)
print("Precision:",precision_score(Y_test,Y_pred)) # Precision = True Positives / (True Positives + False Positives)
print("Recall:",recall_score(Y_test,Y_pred)) #Recall = True Positives / (True Positives + False Negatives)
print("Confusion Matrix:\n",confusion_matrix(Y_test,Y_pred)) #Confusion Matrix = [[True Negatives, False Positives], [False Negatives, True Positives]]


#Save the model
#os.makedirs('model',exist_ok=True)
joblib.dump(pipeline,'churn_model.pkl')