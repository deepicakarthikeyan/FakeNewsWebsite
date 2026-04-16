from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    news = request.form['news'].lower()

fake_keywords = ["fake", "miracle", "100%", "guarantee", "cure", "aliens", "secret", "shocking"]

if any(word in news for word in fake_keywords):
    result = "FAKE NEWS ❌"
else:
    result = "REAL NEWS ✅"

return render_template('index.html', prediction_text=result)


if __name__ == "__main__":
    app.run(debug=True)