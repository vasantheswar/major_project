from flask import Flask, render_template, request, redirect, url_for,jsonify
from flask_cors import CORS
from predict_types import predict_type, predict_tweet, predict_follow
from twitterscraper import tweet_return
from gemini_client import get_personality_prediction
import os

from dotenv import load_dotenv

load_dotenv() # Load environment variables from .env if present

app = Flask(__name__, static_folder="static")
CORS(app)


@app.route('/')
def home():
    return render_template('home.html')  # Landing page

@app.route('/analyze')
def analyze():
    return render_template('analyze.html')  # Prediction tool

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route('/predict', methods=['GET', 'POST'])
def testfn():
    # GET request
    if request.method == 'GET':
        message = {'greeting':'Hello from Flask!'}
        return jsonify(message)  # serialize and use JSON headers
    # POST request
    if request.method == 'POST':
        data = request.get_json()  # parse as JSON
        user_text = data["data"]
        
        # Use Gemini API for personality prediction
        api_key = os.environ.get("GEMINI_API_KEY")
        gemini_result = get_personality_prediction(user_text, api_key)
        
        # Extract type and explanation from Gemini response
        user_type = gemini_result.get("type", "INFJ")
        explanation = gemini_result.get("explanation", "Analysis complete.")
        
        return jsonify({
            "type": str(user_type),
            "explanation": str(explanation)
        }), 200

@app.route('/tweet_pred', methods=['GET', 'POST'])
def tweet():
    # GET request
    if request.method == 'GET':
        return render_template('dashboard.html')
    # POST request
    if request.method == 'POST':
        data = request.get_json()  # parse as JSON
        user_handle = data["handle"]
        tweet_return(user_handle)
        user_type = predict_tweet(user_handle)
        # render_template('result.html')
        return jsonify(user_type),200

@app.route('/follow_pred', methods=['GET', 'POST'])
#endpoint to fetch user followers
def follow_tweet():
    # GET request
    if request.method == 'GET':
        message = {'greeting':'Hello from Flask!'}
        return jsonify(message)  # serialize and use JSON headers
    # POST request
    if request.method == 'POST':
        data = request.get_json()  # parse as JSON
        user_handle = data["handle"]
        # tweet_return(user_handle)
        user_type = predict_follow(user_handle)
        return jsonify({"type":str(user_type)}),200

@app.route('/predict_with_mistral', methods=['POST'])
def predict_with_mistral_route():
    data = request.get_json()
    user_text = data.get("data", "")
    
    # 1. Local Prediction
    local_type = predict_type(user_text)
    
    # 2. Mistral Prediction
    # Try to load API key from env or .env file if loaded
    api_key = os.environ.get("MISTRAL_API_KEY")
    mistral_result = get_mistral_opinion(user_text, api_key)
    
    return jsonify({
        "local_type": str(local_type),
        "mistral_type": mistral_result.get("type", "Unknown"),
        "mistral_explanation": mistral_result.get("explanation", "No explanation available.")
    }), 200

@app.route('/results')
def results():
    """Display research results page"""
    return render_template('results.html')

if __name__ == '__main__' :
    app.config['TEMPLATES_AUTO_RELOAD'] = True
    app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0
    # Use PORT from environment variable (for Railway/production) or default to 8081
    port = int(os.environ.get('PORT', 8081))
    app.run(debug=False, port=port, host='0.0.0.0')