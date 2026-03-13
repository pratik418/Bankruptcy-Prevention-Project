from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from utils.preprocess import load_data
from utils.helper import save_model

# load dataset
X,y = load_data("data/bankruptcy-prevention.xlsx")

# split data
X_train,X_test,y_train,y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# train model
model = LogisticRegression()

model.fit(X_train,y_train)

# prediction
pred = model.predict(X_test)

# accuracy
acc = accuracy_score(y_test,pred)

print("Model Accuracy:",acc)

# save model
save_model(model,"model/model.pkl")

print("Model saved successfully")