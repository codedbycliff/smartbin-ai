from flask import Flask, render_template, request
import os
from model import predict_bin

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['image']

    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        result = predict_bin(filepath)

        if result in ["plastic", "metal", "glass"]:
            alert = "♻️ Recyclable Waste"
        elif result == "paper":
            alert = "📄 Paper Waste"
        else:
            alert = "⚠️ General Waste"

        return render_template('index.html', prediction=result, alert=alert, image=filepath)

if __name__ == '__main__':
    app.run(debug=True)