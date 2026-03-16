import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data = pd.read_excel('dataset/student_data.xlsx')

X = data[['attendance','marks','assignments','fees_paid','study_hours']]
y = data['dropout_risk']

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train,y_train)

model_path = os.path.join(BASE_DIR,'student_model.pkl')

joblib.dump(model, model_path)

print("Model trained successfully")