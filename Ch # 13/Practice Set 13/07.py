from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!\nThis is Afzii_Khan</p>"

if __name__ == "__main__":
    app.run()