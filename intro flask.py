from flask import Flask, request

app = Flask(__name__)    #  object create 

@app.route("/")    # @ mean route decorator 
def home():
  return "hello !"

@app.route("/about")    
def about():
  return "This is my first flask code in python!"

@app.route("/contact")    
def contact():
  return "Here you can contact with us on tis no. 6006671983!"


# GET OR POST 

@app.route("/submit", methods=["GET","POST"])
def submit():
  if request.method =="POST":
    return "you send the data"
  else:
    return "you are only viewing the data"