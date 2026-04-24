import torch
import torch.nn as nn
import torch.nn.functional as F
from torch_geometric.nn import GCNConv, global_mean_pool


class GCNModel(nn.Module):
    def __init__(self, input_dim, hidden_dim=64, output_dim=3):
        """
        input_dim  : Number of input features per node
        hidden_dim : Hidden layer size
        output_dim : Number of classes (0=Healthy, 1=Warning, 2=Breakdown)
        """
        super(GCNModel, self).__init__()

        # 🔹 GCN Layers
        self.conv1 = GCNConv(input_dim, hidden_dim)
        self.conv2 = GCNConv(hidden_dim, hidden_dim)

        # 🔹 Batch Normalization (improves training stability)
        self.bn1 = nn.BatchNorm1d(hidden_dim)
        self.bn2 = nn.BatchNorm1d(hidden_dim)

        # 🔹 Fully Connected Layers
        self.fc1 = nn.Linear(hidden_dim, 32)
        self.fc2 = nn.Linear(32, output_dim)

        # 🔹 Dropout
        self.dropout = nn.Dropout(p=0.3)

    def forward(self, x, edge_index, batch=None):
        """
        x           : Node feature matrix [num_nodes, num_features]
        edge_index  : Graph connectivity [2, num_edges]
        batch       : Batch vector (optional for multiple graphs)
        """

        # 🔥 GCN Layer 1
        x = self.conv1(x, edge_index)
        x = self.bn1(x)
        x = F.relu(x)
        x = self.dropout(x)

        # 🔥 GCN Layer 2
        x = self.conv2(x, edge_index)
        x = self.bn2(x)
        x = F.relu(x)

        # 🔹 Pooling (Graph-level output)
        

        # 🔹 Fully Connected Layers
        x = self.fc1(x)
        x = F.relu(x)
        x = self.dropout(x)

        x = self.fc2(x)

        # 🔹 Output probabilities (log_softmax for classification)
        return F.log_softmax(x, dim=1)


# -------------------------------
# 🔹 Load Model Utility
# -------------------------------
def load_model(model_path, input_dim, hidden_dim=64, output_dim=3):
    """
    Loads trained GCN model for inference
    """
    model = GCNModel(input_dim, hidden_dim, output_dim)
    model.load_state_dict(torch.load(model_path, map_location=torch.device('cpu')))
    model.eval()
    return model