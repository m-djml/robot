import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv(
    "accel_data_1.csv",
    header=None,
    names=["ax", "ay", "az", "label", "numero"]
)

# on garde uniquement l'enregistrement numéro 2
df = df[df["numero"] == 3].copy()
if df.empty:
    raise ValueError("Aucun enregistrement numéro 2 trouvé.")

# différences entre lignes successives
diff = df[["ax", "ay", "az"]].diff()

# norme du changement
df["variation"] = np.sqrt(
    diff["ax"]**2 +
    diff["ay"]**2 +
    diff["az"]**2
)

# plot
plt.figure(figsize=(14, 5))

plt.plot(df.index, df["variation"])

plt.title("Variation de l'accélération - Enregistrement 2")
plt.xlabel("Numéro de l'échantillon")
plt.ylabel("Variation (unités brutes)")
plt.grid(True)

plt.tight_layout()
plt.show()