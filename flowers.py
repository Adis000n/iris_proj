import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model
df1 = pd.read_csv('C:\Pliki\ML\python_basics\.venv\data3.csv')

def showPlot():
    # Create figure with two subplots
    plt.figure(figsize=(12, 5))
    
    # First subplot - Length
    plt.subplot(1, 2, 1)
    x_s = []
    y_s = []
    x_a = []
    y_a = []
    x_c = []
    y_c = []
    
    for i in range(len(df1)):
        if df1.loc[i]["species"]== "setosa":
            y_s.append(df1.loc[i]["petal_length"])
            x_s.append(df1.loc[i]["sepal_length"]) 
        elif df1.loc[i]["species"]== "virginica":
            y_a.append(df1.loc[i]["petal_length"])
            x_a.append(df1.loc[i]["sepal_length"]) 
        elif df1.loc[i]["species"] == "versicolor":
            y_c.append(df1.loc[i]["petal_length"])
            x_c.append(df1.loc[i]["sepal_length"]) 

    plt.scatter(x_s, y_s, color='m', label='setosa')
    plt.scatter(x_c, y_c, color='b', label='versicolor')
    plt.scatter(x_a, y_a, color='r', label='virginica')
    plt.xlabel("długość działek")
    plt.ylabel("długość płatków")
    plt.title("Długość")
    plt.legend()
    
    # Second subplot - Width
    plt.subplot(1, 2, 2)
    x_s = []
    y_s = []
    x_a = []
    y_a = []
    x_c = []
    y_c = []
    
    for i in range(len(df1)):
        if df1.loc[i]["species"]== "setosa":
            y_s.append(df1.loc[i]["petal_width"])
            x_s.append(df1.loc[i]["sepal_width"]) 
        elif df1.loc[i]["species"]== "virginica":
            y_a.append(df1.loc[i]["petal_width"])
            x_a.append(df1.loc[i]["sepal_width"]) 
        elif df1.loc[i]["species"] == "versicolor":
            y_c.append(df1.loc[i]["petal_width"])
            x_c.append(df1.loc[i]["sepal_width"]) 

    plt.scatter(x_s, y_s, color='m', label='setosa')
    plt.scatter(x_c, y_c, color='b', label='versicolor')
    plt.scatter(x_a, y_a, color='r', label='virginica')
    plt.xlabel("szerokość działek")
    plt.ylabel("szerokść płatków")
    plt.title("Szerokość")
    plt.legend()
    
    plt.tight_layout()
    plt.show(block=False)
    plt.pause(0.1)  # Small pause to ensure window displays




def predictIris():
    print("Wpisz długość działki kielicha:")
    prompt = float(input())
    print("Wpisz długość płatka:")
    prompt2 = float(input())
    
    x = df1[['sepal_length', 'petal_length']]
    y =[]
    for species in df1['species']:
        if species == "setosa":
            y.append(0)
        if species == "versicolor":
            y.append(1)
        if species == "virginica":
            y.append(2)
    regr = linear_model.LinearRegression()
    regr.fit(x, y)

    input_data = pd.DataFrame([[prompt, prompt2]], columns=['sepal_length', 'petal_length'])
    pred_species = regr.predict(input_data)
    final = round(pred_species[0])

    if final == 0:
        tekst = "setosa"
    elif final == 1:
        tekst = "versicolor"
    elif final == 2:
        tekst = "virginica"
    print(f"Wynik przewidywania {pred_species}, jest to prawdopodobnie Irys gatunku {tekst}")


showPlot()
predictIris()
plt.show()  # Keep plot window open until closed

