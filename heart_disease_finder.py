import pandas as pd
import sklearn.neighbors as knn
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
mydata = pd.read_csv("heart.csv")
x = mydata[["age","sex","cp","trestbps","chol","fbs","restecg","thalach","exang","oldpeak","slope","ca","thal"]]
y = mydata[["target"]]
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2)
print(x_test)
model = knn.KNeighborsClassifier(n_neighbors=3)
model.fit(x_train,y_train)
y_pred=model.predict(x_test)
print("Accuracy Score=",accuracy_score(y_test,y_pred))
getage=float(input("Enter your age:"))
getsex=float(input("Enter your sex:"))
getcp=float(input("Enter your cp:"))
gettrestbps=float(input("Enter your trestbps:"))
getchol=float(input("Enter your chol:"))
getfbs=float(input("Enter your fbs:"))
getrestecg=float(input("Enter your restecg:"))
getthalach=float(input("Enter your thalach:"))
getexang=float(input("Enter your exang:"))
getoldpeak=float(input("Ente your oldpeak:"))
getslope=float(input("Enter your slope:"))
getca=float(input("Enter your ca:"))
getthal=float(input("Enter your thal:"))
result=model.predict(([[getage,getsex,getcp,gettrestbps,getchol,getfbs,getrestecg,getthalach,getexang,getoldpeak,getslope,getca,getthal]]))
if (result[0]==1):
    print("The patient has heart disease.")
else:
    print("The patient don't have heart disease.")

