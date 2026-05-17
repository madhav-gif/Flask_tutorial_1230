from flask import Flask

main = Flask(__name__)

@main.route("/")
def home ():
    return "Hey flask how are you!!!"

@main.route("/user/<name>/<city>")
def info (name,city):
    return f"Hi {name} from {city}"

main.run(debug=True)