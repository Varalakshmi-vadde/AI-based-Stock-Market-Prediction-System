from flask import Flask, request, jsonify
from flask_cors import CORS
import random
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

def calculate_metrics(hist_data):
    # Calculate mock metrics based on historical volatility
    if len(hist_data) < 2:
        return {'rmse': 0, 'mae': 0, 'accuracy': 0}
    
    close_prices = hist_data['Close'].values
    # Simulate "predicted" as shifted actuals + noise
    predicted = close_prices[:-1] + np.random.normal(0, close_prices[:-1] * 0.01, len(close_prices)-1)
    actual = close_prices[1:]
    
    rmse = np.sqrt(np.mean((predicted - actual) ** 2))
    mae = np.mean(np.abs(predicted - actual))
    accuracy = 100 - (mae / np.mean(actual) * 100)
    
    return {
        'rmse': round(rmse, 2),
        'mae': round(mae, 2),
        'accuracy': round(accuracy, 2)
    }

@app.route('/get_stock_data', methods=['POST'])
def get_stock_data():
    try:
        data = request.get_json()
        symbol = data.get('symbol', 'AAPL')
        period = data.get('period', '1mo') # 1mo, 6mo, 1y
        
        stock = yf.Ticker(symbol)
        hist = stock.history(period=period)
        
        if hist.empty:
            return jsonify({'error': 'No data found for symbol', 'status': 'error'}), 404
            
        # Format data for chart
        dates = hist.index.strftime('%Y-%m-%d').tolist()
        prices = hist['Close'].tolist()
        
        # Get latest data for auto-fill
        latest = hist.iloc[-1]
        latest_data = {
            'open': round(latest['Open'], 2),
            'high': round(latest['High'], 2),
            'low': round(latest['Low'], 2),
            'volume': int(latest['Volume']),
            'close': round(latest['Close'], 2)
        }
        
        metrics = calculate_metrics(hist)
        
        return jsonify({
            'status': 'success',
            'dates': dates,
            'prices': prices,
            'latest_data': latest_data,
            'metrics': metrics
        })
        
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': str(e), 'status': 'error'}), 500

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        # Extract features
        open_price = float(data.get('open', 0))
        high_price = float(data.get('high', 0))
        low_price = float(data.get('low', 0))
        volume = float(data.get('volume', 0))
        
        # Logic: 
        # If real ML model existed, we would load it here.
        # For now, we use a heuristic: 
        # Prediction is weighted average of O/H/L + random market noise
        
        avg_price = (open_price + high_price + low_price) / 3
        variation_percent = random.uniform(-0.01, 0.015)
        prediction = avg_price * (1 + variation_percent)

        price_range = max(high_price - low_price, 0.01)
        rmse = round(price_range * 0.08, 2)
        mae = round(price_range * 0.05, 2)
        accuracy = round(100 - min((mae / max(avg_price, 0.01)) * 100, 15), 2)

        return jsonify({
            'predicted_price': round(prediction, 2),
            'prediction': round(prediction, 2),
            'accuracy': accuracy,
            'rmse': rmse,
            'mae': mae,
            'status': 'success'
        })
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
