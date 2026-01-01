import numpy as np
from sklearn.linear_model import LinearRegression

def estimate_elasticity(df):

    # Estimates price elasticity using log-log regression.
    
    df = df.copy()
    df["log_price"] = np.log(df["unit_price"])
    df["log_demand"] = np.log(df["qty"])

    model = LinearRegression()
    model.fit(df[["log_price"]], df["log_demand"])

    return model.coef_[0]
