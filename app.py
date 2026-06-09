from fastapi import FastAPI
import joblib
import numpy as np

app = FastAPI()

# Load trained model
model = joblib.load("model.pkl")

# ================================
# 📍 LOCATION-BASED PRICING
# ================================
def get_dynamic_price(location):

    base_prices = {
        "chennai": (410, 58000, 1100, 8),
        "mumbai": (430, 60000, 1400, 9),
        "delhi": (390, 56000, 1200, 7),
        "bangalore": (420, 59000, 1300, 8)
    }

    cement, steel, sand, brick = base_prices.get(location.lower(), (400, 58000, 1200, 8))

    # small fluctuation
    cement *= np.random.uniform(0.98, 1.02)
    steel *= np.random.uniform(0.98, 1.02)
    sand *= np.random.uniform(0.98, 1.02)
    brick *= np.random.uniform(0.98, 1.02)

    return cement, steel, sand, brick


# ================================
# 🚀 MAIN API
# ================================
@app.get("/predict")
def predict(plot_area: float, floors: int, parking: int, location: str):

    # 🔧 Feature engineering (same as training)
    total_area = plot_area * floors
    area_per_floor = plot_area / (floors + 1e-5)
    is_large_plot = int(plot_area > 2000)

    input_data = [[
        plot_area,
        floors,
        parking,
        total_area,
        area_per_floor,
        is_large_plot
    ]]

    # 🤖 ML Prediction
    pred = model.predict(input_data)[0]

    cement, steel, sand, bricks = pred

    # 💰 Dynamic pricing
    cement_p, steel_p, sand_p, brick_p = get_dynamic_price(location)

    cement_cost = cement * cement_p
    steel_cost = steel * steel_p
    sand_cost = sand * sand_p
    brick_cost = bricks * brick_p

    total_cost = cement_cost + steel_cost + sand_cost + brick_cost

    return {
        "materials": {
            "cement_bags": int(cement),
            "steel_tons": round(steel, 2),
            "sand_tons": round(sand, 2),
            "bricks": int(bricks)
        },
        "rates": {
            "cement_per_bag": int(cement_p),
            "steel_per_ton": int(steel_p),
            "sand_per_ton": int(sand_p),
            "brick_per_unit": int(brick_p)
        },
        "cost": {
            "cement_cost": int(cement_cost),
            "steel_cost": int(steel_cost),
            "sand_cost": int(sand_cost),
            "brick_cost": int(brick_cost),
            "total_cost": int(total_cost)
        }
    }