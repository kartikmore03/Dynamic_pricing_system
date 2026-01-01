import streamlit as st
import pandas as pd
import numpy as np

from src.model_loader import load_models, load_data
from src.predictor import predict
from src.elasticity import estimate_elasticity
from src.pricing import recommend_price
from src.metrics import regression_metrics

# App configuration
st.set_page_config(
    page_title="Elasticity-Driven Dynamic Pricing System",
    layout="wide"
)

st.title("Elasticity-Driven Dynamic Pricing System")
st.caption("Interactive pricing simulator using trained demand models")

# Load processed data and trained models
df = load_data()
gb_model, xgb_model = load_models()

# Define feature list used during training
features = [
    "unit_price",
    "lag_price",
    "avg_comp_price",
    "price_diff_comp",
    "freight_price",
    "product_weight_g",
    "product_score",
    "product_photos_qty",
    "customers",
    "weekday",
    "weekend",
    "holiday",
    "month",
    "year",
    "lag_qty_1",
    "lag_qty_7",
    "is_promo"
]

X = df[features]
y = df["qty"]

# Run inference using both models
gb_preds = predict(gb_model, X)
xgb_preds = predict(xgb_model, X)

# Display model performance metrics
# st.subheader("📊 Model Performance")

# metrics_df = pd.DataFrame(
#     [
#         regression_metrics(y, gb_preds),
#         regression_metrics(y, xgb_preds)
#     ],
#     index=["Gradient Boosting", "XGBoost"]
# )

# st.dataframe(metrics_df, use_container_width=True)

# Estimate price elasticity from historical data
base_elasticity = estimate_elasticity(df)

# st.subheader("📉 Estimated Price Elasticity")
# st.metric(
#     label="Elasticity (price vs demand)",
#     value=round(base_elasticity, 3)
# )
# st.caption("Negative value means demand decreases as price increases")

# Core pricing inputs
st.subheader("💰 Dynamic Pricing Simulator")

base_price = float(df["unit_price"].mean())
default_cost = float(base_price * 0.6)
base_demand = float(df["qty"].mean())

price_input = st.slider(
    "Test Price",
    min_value=float(base_price * 0.7),
    max_value=float(base_price * 1.5),
    value=float(base_price),
    step=1.0
)

cost_price = st.slider(
    "Cost Price",
    min_value=float(base_price * 0.3),
    max_value=float(base_price * 0.9),
    value=default_cost,
    step=1.0
)

# Elasticity control
st.subheader("⚙️ Elasticity Control")

use_manual_elasticity = st.checkbox("Override Elasticity")

if use_manual_elasticity:
    elasticity = st.slider(
        "Manual Elasticity Value",
        min_value=-3.0,
        max_value=0.0,
        value=float(base_elasticity),
        step=0.05
    )
else:
    elasticity = base_elasticity

# Demand scenario control
st.subheader("📦 Demand Scenario Control")

demand_multiplier = st.slider(
    "Demand Scenario Multiplier",
    min_value=0.5,
    max_value=1.5,
    value=1.0,
    step=0.05
)

adjusted_base_demand = base_demand * demand_multiplier

# Pricing strategy configuration
st.subheader("🧠 Pricing Strategy Controls")

high_inc = st.slider(
    "Price increase when demand is highly sensitive (%)",
    min_value=1,
    max_value=10,
    value=5
) / 100

low_inc = st.slider(
    "Price increase when demand is less sensitive (%)",
    min_value=1,
    max_value=10,
    value=2
) / 100

# Demand adjustment using elasticity formula
adjusted_demand = adjusted_base_demand * (price_input / base_price) ** elasticity

# Generate price recommendation
recommended_price, profit_per_unit = recommend_price(
    base_price=price_input,
    elasticity=elasticity,
    cost=cost_price,
    high_sensitivity_increase=high_inc,
    low_sensitivity_increase=low_inc
)

# Display final pricing output
st.subheader("📌 Pricing Recommendation")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Adjusted Demand (units)",
    int(adjusted_demand)
)

col2.metric(
    "Recommended Price",
    round(recommended_price, 2)
)

col3.metric(
    "Expected Profit per Unit",
    round(profit_per_unit, 2)
)

