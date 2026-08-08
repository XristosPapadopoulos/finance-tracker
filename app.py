from flask import Flask, request, jsonify, render_template
from data_processor import process_unit
import os

app = Flask(__name__)

# Ορίζουμε τον φάκελο uploads
UPLOAD_FOLDER = 'uploads'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
        
    uploaded_file = request.files['file']
    
    # 1. Βεβαιωνόμαστε ότι ο φάκελος uploads υπάρχει (αν δεν υπάρχει, τον δημιουργεί)
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    
    # 2. Ορίζουμε το μονοπάτι
    file_path = os.path.join(UPLOAD_FOLDER, uploaded_file.filename)
    
    # 3. Αποθήκευση, επεξεργασία και διαγραφή
    uploaded_file.save(file_path)
    result = process_unit(file_path)
    os.remove(file_path)
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)