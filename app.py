from flask import Flask, render_template, request, jsonify
import os

from utils.extract_text import extract_text
from utils.summarize import summarize_text
from utils.translate import translate_text
from utils.chatbot import ask_document
from utils.converter import convert_document

app = Flask(__name__)

# folders
UPLOAD_FOLDER = "uploads"
CONVERTED_FOLDER = "converted"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["CONVERTED_FOLDER"] = CONVERTED_FOLDER

# create folders if not exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CONVERTED_FOLDER, exist_ok=True)

# global variable
document_text = ""


# ✅ HOME ROUTE
@app.route("/")
def home():
    return render_template("index.html")


# ✅ UPLOAD FILE
@app.route("/upload", methods=["POST"])
def upload():
    global document_text

    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"})

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "Empty filename"})

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    document_text = extract_text(filepath)

    return jsonify({
        "message": "Document uploaded successfully",
        "text": document_text[:1000]
    })


# ✅ SUMMARIZE
@app.route("/summarize", methods=["POST"])
def summarize():
    global document_text

    if not document_text:
        return jsonify({"error": "No document uploaded"})

    summary = summarize_text(document_text)

    return jsonify({"summary": summary})


# ✅ TRANSLATE
@app.route("/translate", methods=["POST"])
def translate():
    global document_text

    if not document_text:
        return jsonify({"error": "No document uploaded"})

    data = request.get_json()
    language = data.get("language", "en")

    translated = translate_text(document_text, language)

    return jsonify({"translated": translated})


# ✅ CHAT WITH DOCUMENT
@app.route("/chat", methods=["POST"])
def chat():
    global document_text

    if not document_text:
        return jsonify({"error": "No document uploaded"})

    data = request.get_json()
    question = data.get("question", "")

    answer = ask_document(document_text, question)

    return jsonify({"answer": answer})


# ✅ CONVERT DOCUMENT
@app.route("/convert", methods=["POST"])
def convert():
    data = request.get_json()

    filename = data.get("filename")
    output_format = data.get("format", "pdf")

    input_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    if not os.path.exists(input_path):
        return jsonify({"error": "File not found"})

    output_path = os.path.join(
        app.config["CONVERTED_FOLDER"],
        f"output.{output_format}"
    )

    result = convert_document(input_path, output_format)

    return jsonify({"converted_file": result})


# ✅ RUN SERVER (VERY IMPORTANT)
if __name__ == "__main__":
    print("🔥 Starting Flask server...")
    app.run(debug=True, port=5000)