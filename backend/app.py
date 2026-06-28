import os
import joblib
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    jwt_required,
    get_jwt_identity
)

app = Flask(__name__)

# --- Database & JWT Configurations ---
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Updated with a cryptographically secure 64-character hex key to fix InsecureKeyLengthWarning
app.config["JWT_SECRET_KEY"] = "4a7b9e2c1f8d3a6b5c9e2f4a7b0e1d8c3f5a6b9c2d1e4f7a0b3c6d9e2f5a8b1c"

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
jwt = JWTManager(app)
# --- CORS Configuration ---
CORS(
    app,
    resources={r"/*": {"origins": ["http://localhost:5173", "http://127.0.0.1:5173"]}}
)

# --- Path Configurations ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")

MODEL_PATH = os.path.join(MODEL_DIR, "disease_model.pkl")
SYMPTOM_COLUMNS_PATH = os.path.join(MODEL_DIR, "symptom_columns.pkl")
DISEASE_CLASSES_PATH = os.path.join(MODEL_DIR, "disease_classes.pkl")

# --- ML Model Loads ---
model = joblib.load(MODEL_PATH)
symptom_columns = joblib.load(SYMPTOM_COLUMNS_PATH)
disease_classes = joblib.load(DISEASE_CLASSES_PATH)
symptom_set = set(symptom_columns)

SHORTLIST_DISEASES = {
    "Common Cold",
    "Pneumonia",
    "Bronchial Asthma",
    "Dengue",
    "Malaria",
    "Typhoid",
    "Gastroenteritis",
    "GERD"
}

SYMPTOM_ALIAS = {
    "fever": "high_fever",
    "high fever": "high_fever",
    "mild fever": "mild_fever",
    "body pain": "muscle_pain",
    "body_pain": "muscle_pain",
    "stomach ache": "stomach_pain",
    "stomach pain": "stomach_pain",
    "belly pain": "abdominal_pain",
    "abdominal pain": "abdominal_pain",
    "joint pain": "joint_pain",
    "head pain": "headache",
    "vomit": "vomiting",
    "loose motion": "diarrhoea",
    "loose motions": "diarrhoea",
    "diarrhea": "diarrhoea",
    "breathing problem": "breathlessness",
    "breathing difficulty": "breathlessness",
    "runny nose": "continuous_sneezing",
    "blocked nose": "congestion",
    "acid reflux": "acidity",
    "gas": "acidity",
    "tiredness": "fatigue"
}

# --- Database Models ---
class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

# --- Helper Functions ---
def normalize_one(symptom):
    s = str(symptom).strip().lower()
    if s in SYMPTOM_ALIAS:
        s = SYMPTOM_ALIAS[s]
    s = s.replace(" ", "_")
    return s


def normalize_symptoms(symptoms):
    normalized = []
    for s in symptoms:
        x = normalize_one(s)
        if x and x not in normalized:
            normalized.append(x)
    return normalized


def build_input(symptoms):
    input_data = {symptom: 0 for symptom in symptom_columns}
    matched = []

    for symptom in symptoms:
        if symptom in input_data:
            input_data[symptom] = 1
            matched.append(symptom)

    return pd.DataFrame([input_data]), matched


def get_pattern_message(symptoms):
    symptom_values = set(symptoms)

    respiratory = {
        "cough", "high_fever", "breathlessness", "phlegm",
        "continuous_sneezing", "congestion", "chest_pain", "patches_in_throat"
    }
    gastro = {
        "vomiting", "diarrhoea", "stomach_pain", "acidity",
        "indigestion", "abdominal_pain", "nausea"
    }
    vector = {
        "high_fever", "joint_pain", "headache", "chills",
        "sweating", "vomiting", "fatigue", "pain_behind_the_eyes"
    }
    reflux = {"acidity", "indigestion", "chest_pain", "cough", "stomach_pain"}

    scores = {
        "respiratory": len(symptom_values & respiratory),
        "gastro": len(symptom_values & gastro),
        "vector": len(symptom_values & vector),
        "reflux": len(symptom_values & reflux),
    }

    best_group = max(scores, key=scores.get)
    best_score = scores[best_group]

    if best_score < 2:
        return "Insufficient symptom specificity. Add more symptoms for better preliminary guidance."

    messages = {
        "respiratory": "Symptoms mostly match a respiratory pattern.",
        "gastro": "Symptoms mostly match a gastrointestinal pattern.",
        "vector": "Symptoms mostly match a fever or vector-borne pattern.",
        "reflux": "Symptoms partly match an acidity or reflux-related pattern."
    }

    return messages[best_group]


def build_confidence_note(best_confidence):
    if best_confidence < 40:
        return "Prediction confidence is low. Treat this as preliminary awareness support only."
    if best_confidence < 60:
        return "Prediction confidence is moderate. Review the shortlist carefully and verify clinically."
    return "Prediction confidence is relatively stronger, but this still does not replace medical evaluation."


# --- Error Handlers ---
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "success": False,
        "error": "Route not found"
    }), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({
        "success": False,
        "error": "Internal server error"
    }), 500


# --- API Routes ---
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "success": True,
        "message": "AI Digital Health Assistant API is running"
    }), 200


@app.route("/register", methods=["POST"])
def register():
    data = request.json

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username or not email or not password:
        return jsonify({
            "success": False,
            "message": "All fields are required"
        }), 400

    user = User.query.filter_by(email=email).first()

    if user:
        return jsonify({
            "success": False,
            "message": "Email already exists"
        }), 400

    hashed = bcrypt.generate_password_hash(password).decode("utf-8")

    new_user = User(
        username=username,
        email=email,
        password=hashed
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Registration Successful"
    })


@app.route("/login", methods=["POST"])
def login():
    data = request.json

    email = data.get("email")
    password = data.get("password")

    user = User.query.filter_by(email=email).first()

    if not user:
        return jsonify({
            "success": False,
            "message": "Invalid Email"
        }), 401

    if not bcrypt.check_password_hash(user.password, password):
        return jsonify({
            "success": False,
            "message": "Wrong Password"
        }), 401

    token = create_access_token(identity=str(user.id))

    return jsonify({
        "success": True,
        "token": token,
        "username": user.username,
        "email": user.email
    })


@app.route("/profile", methods=["GET"])
@jwt_required()
def profile():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    return jsonify({
        "username": user.username,
        "email": user.email
    })


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(silent=True)

        if not data:
            return jsonify({
                "success": False,
                "error": "Invalid or missing JSON payload"
            }), 400

        raw_symptoms = data.get("symptoms", [])

        if not isinstance(raw_symptoms, list):
            return jsonify({
                "success": False,
                "error": "Symptoms must be provided as a list"
            }), 400

        selected_symptoms = normalize_symptoms(raw_symptoms)

        if len(selected_symptoms) < 3:
            return jsonify({
                "success": False,
                "predicted_disease": "Insufficient symptoms",
                "selected_symptoms": selected_symptoms,
                "matched_symptoms": [],
                "top_3_predictions": [],
                "confidence_note": "Please select at least 3 symptoms for more meaningful preliminary analysis.",
                "pattern_message": "Too few symptoms to classify reliably.",
                "status_message": "Minimum symptom count not met."
            }), 400

        input_df, matched_symptoms = build_input(selected_symptoms)

        if len(matched_symptoms) < 2:
            return jsonify({
                "success": False,
                "predicted_disease": "Unknown",
                "selected_symptoms": selected_symptoms,
                "matched_symptoms": matched_symptoms,
                "top_3_predictions": [],
                "confidence_note": "Too few symptoms matched the trained model features.",
                "pattern_message": "Entered symptoms do not sufficiently match the trained dataset.",
                "status_message": "Insufficient symptom-feature match."
            }), 200

        probabilities = model.predict_proba(input_df)[0]
        class_names = getattr(model, "classes_", disease_classes)

        predictions = []
        for disease, prob in zip(class_names, probabilities):
            if disease in SHORTLIST_DISEASES:
                predictions.append({
                    "disease": disease,
                    "confidence": round(float(prob) * 100, 2)
                })

        predictions = sorted(predictions, key=lambda x: x["confidence"], reverse=True)
        top_3 = predictions[:3]
        best_prediction = top_3[0] if top_3 else {"disease": "Unknown", "confidence": 0}

        return jsonify({
            "success": True,
            "predicted_disease": best_prediction["disease"],
            "selected_symptoms": selected_symptoms,
            "matched_symptoms": matched_symptoms,
            "top_3_predictions": top_3,
            "confidence_note": build_confidence_note(best_prediction["confidence"]),
            "pattern_message": get_pattern_message(matched_symptoms),
            "status_message": "Preliminary shortlist prediction generated successfully."
        }), 200

    except Exception as e:
        return jsonify({
            "success": False,
            "error": "Prediction processing failed",
            "details": str(e)
        }), 500


# --- Server Start & Database Initialization ---
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)