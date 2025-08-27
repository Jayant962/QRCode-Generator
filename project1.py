import os
from flask import Flask, render_template, request
import qrcode as qr

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html') 

@app.route("/submit", methods=['GET','POST'])
def submit():
    url = request.form.get('url')

    # Always save inside static/
    save_path = os.path.join("static", "output.png")

    if not url:
        img = qr.make("Please Enter a URL")
        img.save(save_path)   # <-- changed line
        return render_template('img.html', error="Please Enter URL")

    img = qr.make(url)
    img.save(save_path)       # <-- changed line
    return render_template('img.html')

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))