import pandas as pd
import numpy as np
import torch
import torch.nn.functional as F

from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from torch_geometric.data import Data
from torch_geometric.nn import GCNConv

ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = ROOT / "data/processed/cleaned_supply_chain.csv"
MODEL_PATH = ROOT / "models/gnn_recovery_model.pth"

DEVICE = torch.device("cpu")


class SupplyChainGNN(torch.nn.Module):

    def __init__(self, input_dim):
        super().__init__()

        self.conv1 = GCNConv(input_dim, 32)
        self.conv2 = GCNConv(32, 16)
        self.output = torch.nn.Linear(16, 1)

    def forward(self, x, edge_index):
        x = self.conv1(x, edge_index)
        x = F.relu(x)

        x = self.conv2(x, edge_index)
        x = F.relu(x)

        return self.output(x).squeeze()


def main():

    print("\n===== ATMOGRAPH GNN TRAINING =====")

    df = pd.read_csv(DATA_PATH)

    features = [
        "disruption_type",
        "industry",
        "supplier_tier",
        "supplier_region",
        "supplier_size",
        "has_backup_supplier",
        "disruption_severity",
        "production_impact_pct",
        "revenue_loss_usd",
        "response_type",
        "response_time_days"
    ]

    X = pd.get_dummies(df[features], dtype=float)

    scaler = StandardScaler()
    X = scaler.fit_transform(X)

    x = torch.tensor(X, dtype=torch.float)

    y_values = df["full_recovery_days"].values
    y = torch.tensor(y_values, dtype=torch.float)

    train_idx, test_idx = train_test_split(
        np.arange(len(df)),
        test_size=0.2,
        random_state=42
    )

    # Build a graph using shared disruption attributes.
    # Each node represents one disruption record.
    # Edges connect records sharing supplier region and industry.

    keys = df["supplier_region"].astype(str) + "_" + df["industry"].astype(str)

    groups = {}
    for idx, key in enumerate(keys):
        groups.setdefault(key, []).append(idx)

    edges = set()

    for group in groups.values():
        if len(group) > 1:
            for i in range(len(group)):
                a = group[i]
                b = group[(i + 1) % len(group)]

                if a != b:
                    edges.add((a, b))
                    edges.add((b, a))

    edge_index = torch.tensor(
        list(edges),
        dtype=torch.long
    ).t().contiguous()

    data = Data(
        x=x,
        edge_index=edge_index,
        y=y
    )

    train_mask = torch.zeros(len(df), dtype=torch.bool)
    test_mask = torch.zeros(len(df), dtype=torch.bool)

    train_mask[train_idx] = True
    test_mask[test_idx] = True

    model = SupplyChainGNN(x.shape[1]).to(DEVICE)

    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=0.001
    )

    for epoch in range(1, 31):

        model.train()
        optimizer.zero_grad()

        predictions = model(data.x, data.edge_index)

        loss = F.mse_loss(
            predictions[train_mask],
            data.y[train_mask]
        )

        loss.backward()
        optimizer.step()

        if epoch % 5 == 0:
            print(f"Epoch {epoch}/30 | Loss: {loss.item():.4f}")

    model.eval()

    with torch.no_grad():
        predictions = model(data.x, data.edge_index)

        y_true = data.y[test_mask].numpy()
        y_pred = predictions[test_mask].numpy()

    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    r2 = r2_score(y_true, y_pred)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

    torch.save({
        "model_state_dict": model.state_dict(),
        "input_dim": x.shape[1],
        "scaler": scaler
    }, MODEL_PATH)

    print("\n===== GNN TRAINING COMPLETE =====")
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("R2 Score:", round(r2, 4))
    print("Model saved:", MODEL_PATH)


if __name__ == "__main__":
    main()
