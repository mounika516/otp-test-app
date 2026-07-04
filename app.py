from flask import Flask, request
import random

app = Flask(__name__)
otp_store = {}

@app.route("/")
def home():
    return "<h2>OTP Test App</h2><a href='/login'>Login</a>"

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return "<form method='POST'><input name='mobile' placeholder='Mobile Number'><button>Send OTP</button></form>"
    mobile = request.form["mobile"]
    otp = str(random.randint(1000, 9999))
    otp_store[mobile] = otp
    return f"OTP sent to {mobile}. (Shown here for test purposes: {otp})<br><a href='/verify?mobile={mobile}'>Enter OTP</a>"

@app.route("/verify", methods=["GET", "POST"])
def verify():
    mobile = request.args.get("mobile") or request.form.get("mobile")
    if request.method == "GET":
        return f"""<form method='POST'>
        <input type='hidden' name='mobile' value='{mobile}'>
        <input name='otp' placeholder='Enter OTP'>
        <button>Verify</button></form>"""
    entered = request.form["otp"]
    correct = otp_store.get(mobile)
    if entered == correct:
        return "Login successful! OTP verified."
    return "Invalid OTP. Try again.", 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
