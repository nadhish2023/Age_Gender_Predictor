from flask import Flask, render_template
from datetime import datetime
import requests

app=Flask(__name__)
cyear= datetime.now().year

@app.route("/")
def hello():
    return render_template("index.html",year=cyear)

@app.route("/<name>")
def guess(name):
    name=name.title()
    age = requests.get(f"https://api.agify.io/?name={name}").json()['age']
    gender = requests.get(f"https://api.genderize.io/?name={name}").json()['gender']
    return render_template("guess.html",year=cyear,name=name,age=age,gender=gender)

if __name__=="__main__":
    app.run(debug=True)
