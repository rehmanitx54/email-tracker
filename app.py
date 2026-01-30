from flask import Flask, request, send_file

app = Flask(__name__)

@app.route("/")
def home():
    return "Email Tracker Running"

@app.route("/track/<id>.png")
def track(id):
    print("EMAIL OPENED:", id)
    print("IP:", request.remote_addr)
    print("UA:", request.headers.get("User-Agent"))
    return send_file("pixel.png", mimetype="image/png")

if __name__ == "__main__":
    app.run()
