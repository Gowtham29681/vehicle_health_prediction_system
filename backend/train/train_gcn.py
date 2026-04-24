import os
import torch
import torch.nn.functional as F
import pandas as pd

from torch_geometric.data import Data
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

from models.gcn_model import GCNModel

# -------------------------------
# 🔹 Paths
# -------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(BASE_DIR, "../data/obd_gnn_dataset_realistic.csv")
MODEL_SAVE_PATH = os.path.join(BASE_DIR, "models", "gcn_model.pth")

# -------------------------------
# 🔹 Load Dataset
# -------------------------------
df = pd.read_csv(DATA_PATH)

df = df.drop(columns=["window_id", "vehicle_id", "window_start"])

# -------------------------------
# 🔹 Features & Labels
# -------------------------------
X = df.drop(columns=["breakdown_label"]).values
y = df["breakdown_label"].values

scaler = StandardScaler()
X = scaler.fit_transform(X)

x = torch.tensor(X, dtype=torch.float)
y = torch.tensor(y, dtype=torch.long)

num_nodes = x.shape[0]

# -------------------------------
# 🔹 Graph Creation
# -------------------------------
edge_list = []

for i in range(num_nodes):
    for j in range(i + 1, i + 6):
        if j < num_nodes:
            edge_list.append([i, j])
            edge_list.append([j, i])

edge_index = torch.tensor(edge_list, dtype=torch.long).t().contiguous()

# -------------------------------
# 🔹 Train/Test Split
# -------------------------------
indices = list(range(num_nodes))
train_idx, test_idx = train_test_split(indices, test_size=0.2, random_state=42)

train_mask = torch.zeros(num_nodes, dtype=torch.bool)
test_mask = torch.zeros(num_nodes, dtype=torch.bool)

train_mask[train_idx] = True
test_mask[test_idx] = True

# -------------------------------
# 🔹 Create Graph Data
# -------------------------------
data = Data(x=x, edge_index=edge_index, y=y)
data.train_mask = train_mask
data.test_mask = test_mask

# -------------------------------
# 🔹 Compute Class Weights (FIX)
# -------------------------------
class_counts = torch.bincount(data.y[data.train_mask])
class_weights = 1.0 / (class_counts.float() + 1e-6)
class_weights = class_weights / class_weights.sum()

print("Class Counts:", class_counts)
print("Class Weights:", class_weights)

# -------------------------------
# 🔹 Model
# -------------------------------
input_dim = x.shape[1]
model = GCNModel(input_dim=input_dim, hidden_dim=64, output_dim=3)

optimizer = torch.optim.Adam(model.parameters(), lr=0.01, weight_decay=5e-4)

# -------------------------------
# 🔹 Training
# -------------------------------
EPOCHS = 50

for epoch in range(EPOCHS):
    model.train()
    optimizer.zero_grad()

    out = model(data.x, data.edge_index)

    loss = F.nll_loss(
        out[data.train_mask],
        data.y[data.train_mask],
        weight=class_weights   # 🔥 KEY FIX
    )

    loss.backward()
    optimizer.step()

    print(f"Epoch {epoch+1}/{EPOCHS}, Loss: {loss.item():.4f}")

# -------------------------------
# 🔹 Evaluation
# -------------------------------
model.eval()
out = model(data.x, data.edge_index)

pred = out.argmax(dim=1).cpu().numpy()
true = data.y.cpu().numpy()

test_pred = pred[data.test_mask.cpu().numpy()]
test_true = true[data.test_mask.cpu().numpy()]

acc = accuracy_score(test_true, test_pred)
precision = precision_score(test_true, test_pred, average="weighted", zero_division=0)
recall = recall_score(test_true, test_pred, average="weighted", zero_division=0)
f1 = f1_score(test_true, test_pred, average="weighted", zero_division=0)

print("\n📊 Evaluation Metrics:")
print(f"Accuracy : {acc:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1 Score : {f1:.4f}")

# -------------------------------
# 🔹 Save Metrics
# -------------------------------
metrics_df = pd.DataFrame([{
    "accuracy": acc,
    "precision": precision,
    "recall": recall,
    "f1_score": f1
}])

metrics_path = os.path.join(BASE_DIR, "train", "gcn_test_metrics.csv")
metrics_df.to_csv(metrics_path, index=False)

# -------------------------------
# 🔹 Save Model
# -------------------------------
os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)

torch.save(model.state_dict(), MODEL_SAVE_PATH)

print(f"\n🔥 Model saved successfully at: {MODEL_SAVE_PATH}")