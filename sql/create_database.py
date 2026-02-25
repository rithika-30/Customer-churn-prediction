import sqlite3
import pandas as pd 

df=pd.read_csv('../data/WA_Fn-UseC_-Telco-Customer-Churn.csv')
#create SQLite database
conn=sqlite3.connect('customer_churn.db')

#create tables(normalized)
customers=df[['customerID','SeniorCitizen','Partner','Dependents']]
customers.to_sql('customers',conn,if_exists='replace',index=False)

services=df[['customerID','tenure','PhoneService','InternetService','OnlineSecurity','TechSupport','Contract']]
services.to_sql('services',conn,if_exists='replace',index=False)

billing=df[['customerID','MonthlyCharges','TotalCharges','PaymentMethod']]
billing.to_sql('billing',conn,if_exists='replace',index=False)

churn=df[['customerID','Churn']]
churn.to_sql('churn',conn,if_exists='replace',index=False)

print("Database created and tables populated successfully!")
conn.close()


print("Database created and tables populated successfully!")    
print("Now you can import this into powerBI")
