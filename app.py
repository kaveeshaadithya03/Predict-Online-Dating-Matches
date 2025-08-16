from flask import Flask, render_template,request
import pickle
import numpy as np

app = Flask(__name__)

def prediction(lst):
    filename = 'model/predictor.pickle'
    with open(filename, 'rb') as file:
        model = pickle.load(file)
    pred_value = model.predict([lst])
    return pred_value

@app.route('/', methods=['POST', 'GET'])
def index():
    pred_value = 0
    if request.method == 'POST':
        Gender = request.form['Gender']
        PurchasedVIP = request.form['PurchasedVIP']
        Income = request.form['Income']
        Children = request.form['Children']
        Age = request.form['Age']
        Attractiveness = request.form['Attractiveness']


        feature_list = []

        feature_list.append(int(Gender))
        feature_list.append(int(PurchasedVIP))
        feature_list.append(int(Income))
        feature_list.append(int(Children))
        feature_list.append(int(Age))
        feature_list.append(int(Attractiveness))

        pred_value = prediction(feature_list)
        pred_value = np.round(pred_value[0],2)

    return render_template("index.html", pred_value=pred_value)

if __name__=="__main__":
    app.run(debug=True)