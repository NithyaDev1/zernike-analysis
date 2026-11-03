import csv
import matplotlib.pyplot as plt


# -------------------------
# Positions
# -------------------------

positions = list(range(-7, 8))


# -------------------------
# Hardcoded predicted Z3
#
# C3_SH ≈ -0.2952 µm per step
#
# Each step = 0.02 mm
# -------------------------

predicted_Z3 = []


for i in positions:

    predicted = 0.76 * i

    predicted_Z3.append(predicted)


# -------------------------
# Storage for Thorlabs values
# -------------------------

thorlabs_Z2 = []
thorlabs_Z3 = []
thorlabs_Z5 = []


# -------------------------
# Read CSV files
# -------------------------

for i in positions:

    filename = f"10292026/xyP{i}MD.csv"


    with open(
        filename,
        newline="",
        encoding="cp1252"
    ) as file:

        rows = list(csv.reader(file))


    # Z2 = Y Tilt
    Z2 = float(rows[45][3])

    # Z3 = X Tilt
    Z3 = float(rows[46][3])

    # Z5 = Defocus
    Z5 = float(rows[48][3])


    thorlabs_Z2.append(Z2)
    thorlabs_Z3.append(Z3)
    thorlabs_Z5.append(Z5)


    print(f"xyP{i}")

    print(
        f"  Predicted Z3: "
        f"{-0.2952 * i:.4f} um"
    )

    print(
        f"  Thorlabs Z3: "
        f"{Z3:.4f} um"
    )

    print(
        f"  Thorlabs Z2: "
        f"{Z2:.4f} um"
    )

    print(
        f"  Thorlabs Z5: "
        f"{Z5:.4f} um"
    )

    print()


# -------------------------
# Plot
# -------------------------

plt.figure(figsize=(10, 6))


plt.plot(
    positions,
    predicted_Z3,
    marker="o",
    label="Predicted Z3 at SH"
)


plt.plot(
    positions,
    thorlabs_Z3,
    marker="o",
    label="Thorlabs Z3 - X Tilt"
)


plt.plot(
    positions,
    thorlabs_Z2,
    marker="o",
    label="Thorlabs Z2 - Y Tilt"
)


plt.plot(
    positions,
    thorlabs_Z5,
    marker="o",
    label="Thorlabs Z5 - Defocus"
)


# -------------------------
# Mark calibrated position
# -------------------------

plt.axvline(
    x=0,
    linestyle="--",
    alpha=0.5
)


# -------------------------
# Labels
# -------------------------

plt.xlabel("Lateral Position")

plt.ylabel("Zernike Coefficient (µm)")

plt.title(
    "Predicted vs Measured Zernike Coefficients"
)


plt.xticks(
    positions,
    [f"P{i}" for i in positions],
    rotation=45
)


plt.legend()

plt.grid(True)

plt.tight_layout()

plt.show()