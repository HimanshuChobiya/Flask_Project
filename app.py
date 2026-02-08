from flask import Flask

app = Flask(__name__)

@app.route('/')

def home():
    print("Home Page!!")
    return "Welcome to the Flask App!!"

if __name__ == "__main__":
    print("Entering into the application")
    app.run(debug=True)