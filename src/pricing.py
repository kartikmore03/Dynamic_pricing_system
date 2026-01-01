def simulate_profit(price, cost, demand):
    demand = max(demand, 0)
    return (price - cost) * demand

def recommend_price(
    base_price,
    elasticity,
    cost,
    high_sensitivity_increase=0.05,
    low_sensitivity_increase=0.02
):
    
    #Elasticity-based pricing rule with configurable thresholds
    if elasticity < -1:
        new_price = base_price * (1 + high_sensitivity_increase)
    else:
        new_price = base_price * (1 + low_sensitivity_increase)

    profit = new_price - cost
    return round(new_price, 2), round(profit, 2)
