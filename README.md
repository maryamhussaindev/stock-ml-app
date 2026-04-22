# Weekly Stock Prediction Using Decision Trees

A machine learning project that predicts whether stock prices will go UP or DOWN next week using Decision Tree classification and technical indicators.

## Features

- Downloads 1-year historical stock data from Yahoo Finance
- Uses 5 technical indicators as features:
  - RSI (Relative Strength Index)
  - MACD (Moving Average Convergence Divergence)
  - SMA_10 (10-day Simple Moving Average)
  - SMA_20 (20-day Simple Moving Average)
  - Volatility
- Predicts next week's price direction (UP/DOWN)
- 70/30 train/test split
- Decision Tree visualization
- LaTeX presentation with results

## Requirements

```
flask
yfinance
pandas
scikit-learn
ta
matplotlib
```

## Installation

1. Install Python (if not installed): https://www.python.org/downloads/
2. Open terminal/command prompt in project folder:
   ```bash
   cd path/to/stock-ml-app
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Project

1. Start the Flask server:
   ```bash
   python app.py
   ```

2. Open your web browser and go to:
   ```
   http://127.0.0.1:5000
   ```

3. Enter a stock symbol (e.g., AAPL, TSLA, GOOGL, MSFT) in the input field

4. Click "Run" button

## Understanding the Results

- **Next Week Prediction**: Shows whether the stock price is predicted to go UP or DOWN
- **Metrics Table**:
  - Accuracy: Percentage of correct predictions
  - F1 Score: Balance between precision and recall
  - Precision: Of predicted UP, how many actually went UP
  - Recall: Of actual UP, how many were correctly predicted
- **Training vs Testing**: 
  - Training: Data used to build the model (70%)
  - Testing/Holdout: Data used to evaluate the model (30%)

## Project Structure

```
stock-ml-app/
├── app.py                 # Flask web server
├── model.py               # ML model and data processing
├── latex_generator.py    # LaTeX presentation generator
├── templates/
│   └── index.html       # HTML frontend
├── outputs/             # Generated files (tree images, PDFs)
├── README.md            # This file
└── requirements.txt    # Python dependencies
```

## Results

The web interface shows:
- Next week prediction (UP/DOWN)
- Classification metrics: Accuracy, F1 Score, Precision, Recall
- Decision tree visualization
- LaTeX presentation (PDF)

## Model Details

- Algorithm: Decision Tree Classifier
- Max Depth: 4
- Train Set: 70%
- Test Set: 30%

## Team

Group 3

## License

MIT