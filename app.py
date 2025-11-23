from flask import Flask, request, jsonify
from flask_cors import CORS # Allows Flutter Web to talk to this server
import pytesseract
from PIL import Image
import io

# --- CONFIGURATION ---
# If on Windows, you might need to point to your tesseract.exe
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

app = Flask(__name__)
CORS(app) # Enable Cross-Origin Resource Sharing for all routes

@app.route('/ocr', methods=['POST'])
def process_ocr():
    try:
        # 1. Check if an image was sent
        if 'image' not in request.files:
            return jsonify({"status": "error", "message": "No image file provided"}), 400

        image_file = request.files['image']
        
        # 2. Open the image directly from memory (no need to save to disk)
        image = Image.open(image_file)

        # 3. Run Tesseract OCR
        # 'preserve_interword_spaces' helps keep the layout somewhat intact
        custom_config = r'--psm 3 -c preserve_interword_spaces=1'
        text = pytesseract.image_to_string(image, lang='eng', config=custom_config)

        # 4. Return the result
        return jsonify({
            "status": "success",
            "text": text
        })

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    # Run on port 5000, accessible to your network
    app.run(host='0.0.0.0', port=5000, debug=True)