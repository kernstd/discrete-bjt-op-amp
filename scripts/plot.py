import csv
import matplotlib.pyplot as plt

def load_csv(filename):
    points = []
    with open(filename) as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            if len(row) == 2:
                try:
                    points.append((float(row[0]), float(row[1])))
                except ValueError:
                    pass
    points.sort(key=lambda x: x[0])
    return [p[0] for p in points], [p[1] for p in points]

d1_in, d1_out = load_csv("opamp_1x.csv")
d2_in, d2_out = load_csv("opamp_2x.csv")
ef_in, ef_out = load_csv("emitter_follower.csv")

plt.figure(figsize=(8.5, 5.5), dpi=150)

plt.plot([0, 5], [0, 5], "k--", alpha=0.35, label="Ideal 1x (Vout = Vin)")
plt.plot([0, 2.5], [0, 5], "k:", alpha=0.35, label="Ideal 2x (Vout = 2·Vin)")

plt.plot(d2_in, d2_out, color="#2ca02c", linewidth=2.2, label="Discrete Op-Amp: 2x Gain (Rf = Rin = 10kΩ)")
plt.plot(d1_in, d1_out, color="#1f77b4", linewidth=2.2, label="Discrete Op-Amp: 1x Gain (Feedback Eliminates Vbe)")
plt.plot(ef_in, ef_out, color="#d62728", linewidth=2.2, label="Single NPN Emitter Follower (~0.6V Vbe Offset)")

plt.axhline(4.4, color="gray", linestyle="-.", alpha=0.5)
plt.text(2.7, 4.48, "Upper Ceiling (~4.4V = VCC - Vbe)", color="#333333", fontsize=8.5)

plt.title("Discrete 7-BJT 1x-2x Op-Amp vs. Open-Loop Emitter Follower (5V Single Supply)")
plt.xlabel("Input Voltage (V)")
plt.ylabel("Output Voltage (V)")
plt.xlim(0, 5)
plt.ylim(0, 5)
plt.grid(True, linestyle="--", alpha=0.4)
plt.legend(loc="lower right", fontsize=8.5)
plt.tight_layout()
plt.savefig("opamp_plot.png")
plt.show()

