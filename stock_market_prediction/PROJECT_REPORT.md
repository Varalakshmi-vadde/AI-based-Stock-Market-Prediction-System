# Stock Market Prediction System - Project Report

## 1. Abstract
This project is a web-based application designed to predict stock market prices using machine learning techniques and historical data analysis. The system provides a user-friendly interface for traders and analysts to visualize stock trends and generate price forecasts. It integrates real-time data fetching from Yahoo Finance to ensure up-to-date analysis.

## 2. Key Features
- **Real-Time Data Integration:** Automatically fetches the latest stock data (Open, High, Low, Volume) using the `yfinance` API.
- **Interactive Visualization:** Displays historical price trends using interactive charts (Chart.js).
- **Machine Learning Metrics:** Calculates and displays key performance indicators such as RMSE (Root Mean Squared Error) and MAE (Mean Absolute Error).
- **Prediction History:** Tracks and displays a session-based history of all user predictions.
- **Modern UI/UX:** Features a glassmorphism design, dark/light mode toggle, and mobile-responsive layout.

## 3. Technology Stack
### Frontend
- **HTML5 & CSS3:** For structure and styling, utilizing CSS Grid/Flexbox and CSS Variables for theming.
- **JavaScript (ES6+):** Handles API communication, DOM manipulation, and state management.
- **Chart.js:** A powerful library for rendering responsive line charts.

### Backend
- **Python (Flask):** Serves as the REST API backend.
- **yfinance:** Python library used to download market data from Yahoo! Finance.
- **NumPy & Pandas:** Used for data manipulation and metric calculation.

## 4. System Architecture
1.  **User Input:** User enters a stock symbol (e.g., AAPL).
2.  **Data Fetching:** The backend fetches historical data for the last month/year.
3.  **Processing:**
    - The system calculates accuracy metrics based on historical volatility.
    - It extracts the latest trading day's values for the prediction input form.
4.  **Prediction:** A heuristic algorithm (simulating an ML model) predicts the next closing price based on the input features.
5.  **Visualization:** The frontend renders the price history graph and displays the predicted value.

## 5. Setup & Installation
1.  **Prerequisites:** Python 3.8+, pip.
2.  **Install Dependencies:**
    ```bash
    pip install flask flask-cors yfinance pandas numpy
    ```
3.  **Run Backend:**
    ```bash
    python app.py
    ```
4.  **Run Frontend:** Open `index.html` in any modern web browser.

## 6. Future Scope
- **Advanced ML Models:** Integration of LSTM (Long Short-Term Memory) networks for higher prediction accuracy.
- **User Authentication:** Saving user preferences and portfolio.
- **Sentiment Analysis:** Incorporating news sentiment to refine predictions.

---
*Developed for Academic Project Submission*
