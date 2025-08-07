from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from utils.parser import parse_resume
from utils.translator import translate_content
from utils.currency import get_price_in_currency

app = Flask(__name__)
CORS(app)

# 1. Resume Upload API
@app.route('/api/upload_resume', methods=['POST'])
def upload_resume():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    file = request.files['file']
    data = parse_resume(file)
    return jsonify(data)

# 2. Translation API
@app.route('/api/translate', methods=['POST'])
def translate():
    body = request.get_json()
    content = body.get("content", {})
    lang = body.get("language", "en")
    translated = translate_content(content, lang)
    return jsonify(translated)

# 3. Currency API
@app.route('/api/get_price', methods=['GET'])
def get_price():
    country = request.args.get("country", "US")
    price = get_price_in_currency(country)
    return jsonify(price)

# Frontend test page
@app.route('/')
def home():
    return render_template("index.html")

if __name__ == '__main__':
    app.run(debug=True)
