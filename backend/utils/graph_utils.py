import torch
import pandas as pd
from sklearn.preprocessing import StandardScaler
from torch_geometric.data import Data


# -------------------------------
# 🔹 Columns to Drop
# -------------------------------
DROP_COLUMNS = ["window_id", "vehicle_id", "window_start"]


# -------------------------------
# 🔹 Preprocess DataFrame
# -------------------------------
def preprocess_dataframe(df, scaler=None, fit_scaler=True):
    """
    Cleans and normalizes the dataset

    Returns:
        x (tensor), scaler
    """

    # Drop unwanted columns
    df = df.drop(columns=DROP_COLUMNS, errors='ignore')

    # If label exists, remove it from features
    if "breakdown_label" in df.columns:
        df = df.drop(columns=["breakdown_label"])

    X = df.values

    # Normalize
    if scaler is None:
        scaler = StandardScaler()

    if fit_scaler:
        X = scaler.fit_transform(X)
    else:
        X = scaler.transform(X)

    x = torch.tensor(X, dtype=torch.float)

    return x, scaler


# -------------------------------
# 🔹 Create Edge Index
# -------------------------------
def create_edge_index(num_nodes, window_size=5):
    """
    Creates edges by connecting nearby nodes
    (temporal relationship)
    """

    edge_list = []

    for i in range(num_nodes):
        for j in range(i + 1, i + window_size + 1):
            if j < num_nodes:
                edge_list.append([i, j])
                edge_list.append([j, i])

    edge_index = torch.tensor(edge_list, dtype=torch.long).t().contiguous()

    return edge_index


# -------------------------------
# 🔹 Create Graph Data Object
# -------------------------------
def create_graph(df, scaler=None, fit_scaler=True):
    """
    Converts CSV DataFrame → PyTorch Geometric Data
    """

    x, scaler = preprocess_dataframe(df, scaler, fit_scaler)

    edge_index = create_edge_index(num_nodes=x.shape[0])

    data = Data(x=x, edge_index=edge_index)

    return data, scaler


# -------------------------------
# 🔹 Create Graph with Labels (Training)
# -------------------------------
def create_graph_with_labels(df):
    """
    Used during training (includes labels + masks)
    """

    # Extract labels
    y = torch.tensor(df["breakdown_label"].values, dtype=torch.long)

    # Create graph
    data, scaler = create_graph(df)

    data.y = y

    return data, scaler