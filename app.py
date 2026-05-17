from flask import Flask, render_template, request
import os
import json

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
HISTORY_FILE = "history.json"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

disease_data = {

    "Tomato Leaf Curl": {

        "english": {
            "pesticide": "Imidacloprid",
            "reason": "Controls whiteflies causing leaf curl."
        },

        "hindi": {
            "pesticide": "इमिडाक्लोप्रिड",
            "reason": "यह लीफ कर्ल को नियंत्रित करता है।"
        },

        "kannada": {
            "pesticide": "ಇಮಿಡಾಕ್ಲೋಪ್ರಿಡ್",
            "reason": "ಇದು ಲೀಫ್ ಕರ್‌ಲ್ ಅನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ."
        }
    },

    "Leaf Spot": {

        "english": {
            "pesticide": "Mancozeb",
            "reason": "Stops fungal leaf spot."
        },

        "hindi": {
            "pesticide": "मैनकोज़ेब",
            "reason": "यह फंगल लीफ स्पॉट को रोकता है।"
        },

        "kannada": {
            "pesticide": "ಮ್ಯಾಂಕೋಜೆಬ್",
            "reason": "ಇದು ಫಂಗಲ್ ಲೀಫ್ ಸ್ಪಾಟ್ ಅನ್ನು ತಡೆಯುತ್ತದೆ."
        }
    },

    "Powdery Mildew": {

        "english": {
            "pesticide": "Sulfur Spray",
            "reason": "Prevents fungal powder formation."
        },

        "hindi": {
            "pesticide": "सल्फर स्प्रे",
            "reason": "यह फंगस को रोकता है।"
        },

        "kannada": {
            "pesticide": "ಸಲ್ಫರ್ ಸ್ಪ್ರೇ",
            "reason": "ಇದು ಫಂಗಸ್ ಹರಡುವುದನ್ನು ತಡೆಯುತ್ತದೆ."
        }
    },

    "Bacterial Blight": {

        "english": {
            "pesticide": "Copper Oxychloride",
            "reason": "Controls bacterial infection."
        },

        "hindi": {
            "pesticide": "कॉपर ऑक्सीक्लोराइड",
            "reason": "यह बैक्टीरियल संक्रमण को नियंत्रित करता है।"
        },

        "kannada": {
            "pesticide": "ಕಾಪರ್ ಆಕ್ಸಿಕ್ಲೋರೈಡ್",
            "reason": "ಇದು ಬ್ಯಾಕ್ಟೀರಿಯಾ ಸೋಂಕನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ."
        }
    },

    "Healthy": {

        "english": {
            "pesticide": "No pesticide needed",
            "reason": "Crop is healthy."
        },

        "hindi": {
            "pesticide": "कीटनाशक की आवश्यकता नहीं",
            "reason": "फसल स्वस्थ है।"
        },

        "kannada": {
            "pesticide": "ಕೀಟನಾಶಕ ಅಗತ್ಯವಿಲ್ಲ",
            "reason": "ಬೆಳೆ ಆರೋಗ್ಯಕರವಾಗಿದೆ."
        }
    }
}


def save_history(item):

    history = []

    if os.path.exists(HISTORY_FILE):

        with open(HISTORY_FILE, "r", encoding="utf-8") as file:

            try:
                history = json.load(file)

            except:
                history = []

    history.append(item)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:

        json.dump(history, file, ensure_ascii=False)


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    file = request.files["file"]

    language = request.form.get("language", "english")

    filename = file.filename

    filepath = os.path.join(UPLOAD_FOLDER, filename)

    file.save(filepath)

    diseases = list(disease_data.keys())

    disease = diseases[len(filename) % 5]

    details = disease_data[disease][language]

    save_history({
        "disease": disease,
        "pesticide": details["pesticide"]
    })

    if language == "hindi":

        shops = [
            "ग्रीन एग्रो शॉप - 2 किमी दूर",
            "फार्मर केयर कीटनाशक - 4 किमी दूर",
            "एग्रीनोवा एग्रो सेंटर - 5 किमी दूर"
        ]

    elif language == "kannada":

        shops = [
            "ಗ್ರೀನ್ ಆಗ್ರೋ ಶಾಪ್ - 2 ಕಿಮೀ ದೂರ",
            "ಫಾರ್ಮರ್ ಕೇರ್ ಕೀಟನಾಶಕ - 4 ಕಿಮೀ ದೂರ",
            "ಅಗ್ರಿನೋವಾ ಆಗ್ರೋ ಸೆಂಟರ್ - 5 ಕಿಮೀ ದೂರ"
        ]

    else:

        shops = [
            "Green Agro Shop - 2km away",
            "Farmer Care Pesticides - 4km away",
            "AgriNova Agro Center - 5km away"
        ]

    return render_template(
        "result.html",
        disease=disease,
        pesticide=details["pesticide"],
        reason=details["reason"],
        image_path=filepath,
        shops=shops,
        language=language
    )


@app.route("/history")
def history():

    history = []

    if os.path.exists(HISTORY_FILE):

        with open(HISTORY_FILE, "r", encoding="utf-8") as file:

            try:
                history = json.load(file)

            except:
                history = []

    return render_template(
        "history.html",
        history=history
    )


@app.route("/guide")
def guide():

    language = request.args.get("lang", "english")

    return render_template(
        "guide.html",
        diseases=disease_data,
        language=language
    )


if __name__ == "__main__":

    app.run(debug=True)