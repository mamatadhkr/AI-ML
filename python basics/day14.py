from sklearn.linear_model import LogisticRegression

#Data (marks → result)
X = [[30], [40], [50], [60], [80]]
y = [0, 0, 1, 1, 1]   

# 0 = Fail, 1 = Pass

# Creating model
model = LogisticRegression()

#Train model
model.fit(X, y)

#User input
marks = int(input("Enter marks: "))

#Predict
result = model.predict([[marks]])

#Output
if result[0] == 1:
    print("Pass")
else:
    print("Fail")