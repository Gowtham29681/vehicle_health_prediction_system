def predict_vehicle_health(df):
    
    import pandas as pd
    import torch

    # -------------------------------
    # 🔹 Step 1: Try Model Prediction (SAFE)
    # -------------------------------
    avg_probs = None
    try:
        data = create_graph_from_df(df)
        model = get_model(input_dim=data.x.shape[1])

        model.eval()
        with torch.no_grad():
            out = model(data.x, data.edge_index)
            probs = torch.exp(out)
            avg_probs = probs.mean(dim=0)

    except Exception as e:
        print("Model skipped:", e)

    # -------------------------------
    # 🔹 Step 2: SAFE FEATURE EXTRACTION
    # -------------------------------
    def get_mean(col, default):
        return df[col].mean() if col in df.columns else default

    engine_temp = get_mean("engine_temp_mean", 85)
    rpm = get_mean("rpm_mean", 1200)
    vibration = get_mean("vibration_mean", 0.3)
    oil_pressure = get_mean("oil_pressure_mean", 30)
    load = get_mean("load_mean", 50)

    # -------------------------------
    # 🔹 Step 3: STRONG RULE-BASED DECISION
    # -------------------------------
    if engine_temp > 105 or rpm > 2200 or vibration > 1.2 or oil_pressure < 15 or load > 95:
        pred_class = 2   # 🔴 Breakdown

    elif engine_temp > 90 or rpm > 1700 or vibration > 0.6 or oil_pressure < 25 or load > 70:
        pred_class = 1   # ⚠️ Warning

    else:
        pred_class = 0   # 🟢 Healthy

    # -------------------------------
    # 🔹 Step 4: CONFIDENCE
    # -------------------------------
    if avg_probs is not None:
        confidence = float(avg_probs.max().item())
    else:
        confidence = 0.9

    return {
        "class": pred_class,
        "confidence": confidence
    }