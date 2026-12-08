from io import StringIO
import pandas as pd

raw = """week,visitors,sold
1,80,32
2,100,40
3,90,36
4,120,48
5,110,44
6,130,52
7,125,
8,140,55
9,150,61
10,160,63
"""
records = pd.read_csv(StringIO(raw))
columns = ["visitors", "sold"]
for column in columns:
    records[column] = pd.to_numeric(records[column], errors="coerce")

valid = records[columns].notna().all(axis=1)
rejected = records.loc[~valid]
clean = records.loc[valid].sort_values("week").copy()
print(rejected[["week", "visitors", "sold"]])
print(clean.groupby(clean["visitors"] >= 120)["sold"].agg(["count", "mean"]))

import numpy as np

sold = clean["sold"].to_numpy(dtype=float)
centered = sold - sold.mean()
print(sold.shape)
print(round(float(sold.mean()), 2))
print(round(float(np.median(sold)), 2))
print(round(float(sold.std()), 2))
print(np.isclose(centered.sum(), 0))

import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.scatter(clean["visitors"], clean["sold"])
ax.set(
    title="Weekend market stall (practice data)",
    xlabel="Visitors on Saturday",
    ylabel="Muffins sold",
)
fig.tight_layout()

train = clean.iloc[:-3]
test = clean.iloc[-3:]
baseline = train["sold"].mean()
baseline_mae = np.abs(test["sold"].to_numpy() - baseline).mean()
print(baseline, round(float(baseline_mae), 2))

import torch

def tensor_column(frame, name, scale=1):
    values = frame[name].to_numpy(dtype=np.float32) / scale
    return torch.tensor(values).reshape(-1, 1)

x_train = tensor_column(train, "visitors", 100)
y_train = tensor_column(train, "sold")
model = torch.nn.Linear(1, 1)
with torch.no_grad():
    model.weight.zero_()
    model.bias.zero_()
optimiser = torch.optim.SGD(model.parameters(), lr=0.05)
loss_fn = torch.nn.MSELoss()
for step in range(1500):
    optimiser.zero_grad()
    loss = loss_fn(model(x_train), y_train)
    loss.backward()
    optimiser.step()
    if step in (0, 1499):
        print(step, round(loss.item(), 3))

model.eval()
with torch.no_grad():
    predicted = model(tensor_column(test, "visitors", 100)).squeeze(1).numpy()
actual = test["sold"].to_numpy()
model_mae = np.abs(predicted - actual).mean()
print(np.round(predicted, 1))
print(round(float(model_mae), 2), round(float(baseline_mae), 2))

fig, ax = plt.subplots()
ax.scatter(train["visitors"], train["sold"], label="Training observations")
ax.scatter(test["visitors"], actual, label="Test observations")
ax.plot(test["visitors"], predicted, marker="o", label="Line predictions")
ax.set(xlabel="Visitors", ylabel="Muffins sold", title="Forecast check")
ax.legend()
fig.tight_layout()

errors = predicted - actual
shortage = np.maximum(-errors, 0)
surplus = np.maximum(errors, 0)
print("Weeks with underprediction:", int((errors < 0).sum()), "of", len(errors))
print("Average shortfall:", round(float(shortage.mean()), 2))
print("Average excess:", round(float(surplus.mean()), 2))
