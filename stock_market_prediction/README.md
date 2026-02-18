# Stock Market Prediction App

This is a simple stock market prediction web application consisting of a frontend and a backend.

## Project Structure

```
stock_market_prediction/
│
├── backend/
│   ├── app.py        # Flask API
│   ├── model.pkl     # (Optional) Trained ML model
│
├── frontend/
│   └── index.html    # Frontend interface
│
├── dataset/
│   └── stock_data.csv # Sample dataset
│
└── README.md
```

## How to Run

### 1. Backend (Flask)

Navigate to the `backend` folder and run the Flask app:

```bash
cd backend
python app.py
```

The server will start at `http://127.0.0.1:5000`.

### 2. Frontend

Open `frontend/index.html` in your browser.

- You can simply double-click the file.
- Or use the "Live Server" extension in VS Code.

## Usage

1. Enter the stock symbol (e.g., AAPL).
2. Enter the Open, High, Low prices and Volume.
3. Click "Predict".
4. The predicted price will appear below the button.

## Note

Currently, the backend uses a mock prediction logic (average of input prices +/- random variation). To use a real model:
1. Train your model and save it as `backend/model.pkl`.
2. Uncomment the model loading lines in `backend/app.py`.
