import os

# -------------------------------
# 🔹 Base Directory
# -------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# -------------------------------
# 🔹 Paths
# -------------------------------

# 📊 Dataset
DATA_PATH = os.path.join(BASE_DIR, "../data/obd_gnn_dataset_realistic.csv")

# 🤖 Model
MODEL_PATH = os.path.join(BASE_DIR, "models/gcn_model.pth")

# 🗄️ Database
DB_PATH = os.path.join(BASE_DIR, "database/db.sqlite3")

# 📈 Metrics file
METRICS_PATH = os.path.join(BASE_DIR, "train/gcn_test_metrics.csv")


# -------------------------------
# 🔹 Model Config
# -------------------------------
INPUT_DIM = None   # will be set dynamically
HIDDEN_DIM = 64
OUTPUT_DIM = 3     # 0=Healthy, 1=Warning, 2=Breakdown


# -------------------------------
# 🔹 Training Config
# -------------------------------
EPOCHS = 50
LEARNING_RATE = 0.01
WEIGHT_DECAY = 5e-4
TEST_SIZE = 0.2
RANDOM_STATE = 42


# -------------------------------
# 🔹 Graph Config
# -------------------------------
WINDOW_SIZE = 5   # how many neighbors to connect


# -------------------------------
# 🔹 Label Mapping
# -------------------------------
LABEL_MAP = {
    0: "Healthy",
    1: "Warning",
    2: "Breakdown"
}


# -------------------------------
# 🔹 Flask Config
# -------------------------------
DEBUG = True
HOST = "0.0.0.0"
PORT = 5000