# End-to-End Fake News Detection System with Chrome Extension

A full-stack machine learning ecosystem that trains NLP classification models and deploys them via a lightweight Python backend API to serve real-time predictions directly inside a Google Chrome extension.

## 📁 Project Components
* **`notebooks/` & `data/`:** Data pipeline using TF-IDF vectorization and machine learning evaluation scripts.
* **`backend-api/`:** A Python application (`app.py`) hosting the serialized model checkpoints to evaluate incoming article text.
* **`chrome-extension/`:** The front-end UI interface injected into the browser to highlight, track, or notify users about the legitimacy of news pages.

## 🛠️ How to Set Up the Extension
1. Open Google Chrome and navigate to `chrome://extensions/`.
2. Enable **Developer mode** in the top right corner.
3. Click **Load unpacked** in the top left corner.
4. Select the `chrome-extension/` folder from this project repository.