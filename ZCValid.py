import csv
import math
import matplotlib.pyplot as plt

# -------------------------
# Known values
# -------------------------
f = 25.0
R_first = 0.744

A = 2.0164
D = 0.49194

positions = []
C4_first_pupil = []
predicted_C4_SH = []
thorlabs_C4 = []

# -------------------------
# Loop through P1 to P9
# -------------------------
for i in range(0, 10):

    delta = -0.50 * i
    filename = f"20261013/1013P{i}MD.csv"

    # C4 at first pupil
    C4_mm = (
        (1 / (4 * math.sqrt(3)))
        * (-delta / (f * (f + delta)))
        * (R_first ** 2)
    )

    C4_um = C4_mm * 1000

    # Predicted C4 after relay, at SH sensor
    C4_SH = C4_um * A * D

    # Extract Thorlabs defocus value
    with open(filename, newline="", encoding="cp1252") as file:
        rows = list(csv.reader(file))

    measured = float(rows[48][3])

    # Store values
    positions.append(i)
    C4_first_pupil.append(C4_um)
    predicted_C4_SH.append(C4_SH)
    thorlabs_C4.append(measured)

    print(f"P{i}")
    print(f"  C4 first pupil: {C4_um:.4f} um")
    print(f"  Predicted C4 at SH: {C4_SH:.4f} um")
    print(f"  Thorlabs C4: {measured:.4f} um")
    print()

# -------------------------
# Plot all three
# -------------------------
plt.figure(figsize=(8, 5))

plt.plot(
    positions,
    C4_first_pupil,
    marker="o",
    label="C4 at First Pupil"
)

plt.plot(
    positions,
    predicted_C4_SH,
    marker="o",
    label="Predicted C4 at SH"
)

plt.plot(
    positions,
    thorlabs_C4,
    marker="o",
    label="Thorlabs C4"
)

plt.xlabel("Position")
plt.ylabel("Defocus Coefficient (µm)")
plt.title("Defocus: First Pupil vs Predicted SH vs Thorlabs")

plt.xticks(positions, [f"P{i}" for i in positions])
plt.ylim(0, 0.9)

plt.legend()
plt.grid(True)

plt.show()