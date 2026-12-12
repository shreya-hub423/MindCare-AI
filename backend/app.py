from flask import Flask,request,jsonify
from flask_cors import CORS
from mdp_model import wellness_recommendation

app = Flask(__name__)
CORS(app)


@app.route("/predict",methods=["POST"])
def predict():

    data=request.json

    action,reward=wellness_recommendation(
        data["stress"],
        data["sleep"],
        data["mood"]
    )

    return jsonify({
        "recommendation":action,
        "reward":reward
    })


app.run(debug=True)