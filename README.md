# Dynamic Pricing System using Machine Learning

Live App: https://dynamic-pricing-system-57pfa36vwafwytsxqvstfg.streamlit.app

## Overview
This project is a machine learning-based dynamic pricing system that suggests optimal product prices to maximize revenue. It simulates real-world pricing strategies used by e-commerce platforms.

## Objective
The objective is to move from static pricing to data-driven pricing by analyzing factors such as product category, time, and competition.

## How It Works
- Uses a retail dataset for training
- Key features include price, competitor price, category, day of week, and month
- A Linear Regression model is used to predict revenue
- The system suggests a price that maximizes predicted revenue

## Results
- Achieved an R² score of approximately 0.75
- Increased simulated revenue by around 20%

## Tech Stack
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit

## How to Run Locally
pip install -r requirements.txt  
streamlit run app.py

## Real-World Relevance
This system demonstrates how businesses can use machine learning to dynamically adjust prices based on market conditions and user behavior, helping improve revenue and competitiveness.
