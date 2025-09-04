import pandas as pd
import numpy as np

# Load CSV
df = pd.read_csv("btc_usd_bars.csv")

# Parse timestamp and filter from June 2024
df["t"] = pd.to_datetime(df["t"], utc=True)
df = df[df["t"] >= "2025-01-01"]

# Sort just in case
df = df.sort_values("t")

# Compute sliding 30-min returns (6 x 5-min bars ahead)
df["return_30m_pct"] = (df["c"].shift(-11) - df["c"]) / df["c"] * 100
returns = df["return_30m_pct"].dropna()

# Calculate mean and std deviation
mean_return = returns.mean()
std_return = returns.std()

print(f"Mean 30-min return: {mean_return:.6f}%")
print(f"Standard deviation of 30-min returns: {std_return:.6f}%\n")

# Define thresholds from -1% to +1% in 0.01% steps
thresholds = np.arange(-1.00, 1.001, 0.01)

# Compute probabilities
results = []
for x in thresholds:
    prob = (returns >= x).mean() * 100  # percentage
    results.append((x, prob))

# Print results
print("Threshold (%) | P(return >= threshold)")
print("--------------------------------------")
for x, prob in results:
    print(f"{x:+.2f}%        | {prob:.2f}%")

# Save results to CSV
pd.DataFrame(results, columns=["threshold_pct", "probability_pct"]).to_csv("btc_return_probs2.csv", index=False)
