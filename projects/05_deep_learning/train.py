"""Train a small CPU MLP on the digits dataset bundled with scikit-learn."""

from copy import deepcopy
from pathlib import Path
from time import perf_counter

import matplotlib.pyplot as plt
import torch
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


def main() -> None:
    torch.manual_seed(42)
    data = load_digits()
    X_train_validation, X_test, y_train_validation, y_test = train_test_split(
        data.data,
        data.target,
        test_size=0.2,
        stratify=data.target,
        random_state=42,
    )
    X_train, X_validation, y_train, y_validation = train_test_split(
        X_train_validation,
        y_train_validation,
        test_size=0.15,
        stratify=y_train_validation,
        random_state=43,
    )
    scaler = StandardScaler().fit(X_train)
    X_train = scaler.transform(X_train).astype("float32")
    X_validation = scaler.transform(X_validation).astype("float32")
    X_test = scaler.transform(X_test).astype("float32")
    train_data = TensorDataset(
        torch.from_numpy(X_train), torch.from_numpy(y_train).long()
    )
    train_loader = DataLoader(
        train_data,
        batch_size=64,
        shuffle=True,
        generator=torch.Generator().manual_seed(42),
    )
    model = nn.Sequential(nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 10))
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
    loss_function = nn.CrossEntropyLoss()
    start = perf_counter()
    train_history: list[float] = []
    validation_history: list[float] = []
    best_validation_loss = float("inf")
    best_state = deepcopy(model.state_dict())
    for epoch in range(30):
        model.train()
        total_loss = 0.0
        for features, labels in train_loader:
            optimizer.zero_grad()
            logits = model(features)
            loss = loss_function(logits, labels)
            loss.backward()
            optimizer.step()
            total_loss += loss.item() * labels.size(0)
        train_loss = total_loss / len(train_data)
        model.eval()
        with torch.no_grad():
            validation_logits = model(torch.from_numpy(X_validation))
            validation_loss = loss_function(
                validation_logits, torch.from_numpy(y_validation).long()
            ).item()
        train_history.append(train_loss)
        validation_history.append(validation_loss)
        if validation_loss < best_validation_loss:
            best_validation_loss = validation_loss
            best_state = deepcopy(model.state_dict())
        if epoch in {0, 9, 19, 29}:
            print(
                f"epoch={epoch + 1:02d} train_loss={train_loss:.4f} "
                f"validation_loss={validation_loss:.4f}"
            )
    model.load_state_dict(best_state)
    output_dir = Path(__file__).resolve().parents[2] / "datasets/processed"
    output_dir.mkdir(parents=True, exist_ok=True)
    plt.plot(train_history, label="train")
    plt.plot(validation_history, label="validation")
    plt.xlabel("Epoch")
    plt.ylabel("Cross-entropy loss")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_dir / "digits_loss_curve.png", dpi=120)
    plt.close()
    model.eval()
    with torch.no_grad():
        logits = model(torch.from_numpy(X_test))
        prediction = logits.argmax(dim=1).numpy()
        accuracy = (prediction == y_test).mean()
    baseline = LogisticRegression(max_iter=2_000, random_state=42)
    baseline.fit(X_train, y_train)
    baseline_prediction = baseline.predict(X_test)
    baseline_accuracy = (baseline_prediction == y_test).mean()
    print("input/logit shape:", (len(X_test), 64), tuple(logits.shape))
    print(f"MLP test accuracy={accuracy:.3f}")
    print(f"Logistic baseline accuracy={baseline_accuracy:.3f}")
    print("MLP confusion matrix:\n", confusion_matrix(y_test, prediction))
    mistakes = [
        (int(y_test[index]), int(prediction[index]))
        for index in range(len(y_test))
        if prediction[index] != y_test[index]
    ][:5]
    print("first (actual, predicted) errors:", mistakes)
    print(f"CPU seconds={perf_counter() - start:.2f}")


if __name__ == "__main__":
    main()

