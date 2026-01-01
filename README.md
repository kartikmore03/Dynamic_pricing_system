**Elasticity-Driven Dynamic Pricing System**

**Overview**

-This project demonstrates a practical dynamic pricing system that combines demand forecasting with price elasticity to support profit-aware pricing decisions.
-Rather than predicting exact sales, the system focuses on how demand responds to price changes and translates those insights into actionable pricing recommendations.

**What This Project Does**

-Models demand behavior using Gradient Boosting and XGBoost
-Estimates price elasticity of demand from historical data
-Simulates pricing, cost, and demand scenarios through an interactive dashboard
-Recommends unit prices and shows expected demand and profit impact

**How Demand Forecasting Is Used**

-Demand forecasting is used to learn demand patterns and price sensitivity, not to predict exact future sales.
-These learned patterns feed into elasticity-based simulations that help evaluate pricing decisions under different scenarios.

**Model Results**

-XGBoost reduced MAE by ~8% compared to Gradient Boosting
-Metrics reflect realistic performance on noisy retail demand data
-Model selection prioritized error stability over high R²

**Interactive Dashboard**

The Streamlit app allows users to:

-Test different selling prices and costs
-Simulate low and high demand scenarios
-Adjust price sensitivity for what-if analysis
-View recommended price and profit per unit in real time

**Tech Stack**

-Python 
-Pandas
-NumPy
-Scikit-learn
-XGBoost
-Streamlit
-Joblib
-Matplotlib