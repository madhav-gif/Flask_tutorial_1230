from flask import Flask

app = Flask(__name__)
@app.route("/")
def home():
    return "Hey developer How are you !!"
@app.route("/about")
def about():
    return "It is about page setup..."

@app.route("/user/<name>/<city>")
def info (name,city):
    return f"{name} from {city}"

@app.route("/user/<roll_no>/<class1>")
def student(roll_no, class1):
    return f"Hii {roll_no} in class {class1}"

app.run(debug=True)