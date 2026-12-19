"""Independent synthetic practice data for Labs 7A and 7B.

Replace with handout Listing 5.1 when available. These signals have no
diagnostic validity. Each row is generated independently.
"""
import numpy as np

FS = 4096
CLASSES = ["Healthy", "Imbalance", "Misalignment", "Bearing fault"]


def make_dataset(n_per_class=200, seed=12):
    rng = np.random.default_rng(seed)
    t = np.arange(1024)/FS
    rows = []
    labels = np.repeat(np.arange(4), n_per_class)
    for c in labels:
        f = rng.uniform(24, 36)
        a = rng.uniform(0.45, 0.95)
        b, d = rng.uniform(0.03, 0.18, 2)
        if c == 1:
            a *= rng.uniform(1.6, 2.2)
        elif c == 2:
            b, d = rng.uniform(0.28, 0.7, 2)
        x = rng.normal(0, rng.uniform(0.07, 0.2), len(t))
        for k, level in enumerate([a, b, d], start=1):
            x += level*np.sin(2*np.pi*k*f*t + rng.uniform(0, 2*np.pi))
        if c == 3:
            # Repeated impacts excite a short, damped bearing resonance.
            tau = np.arange(60)/FS
            resonance = rng.uniform(900, 1100)
            ring = np.exp(-tau/0.002)*np.sin(2*np.pi*resonance*tau)
            interval = round(FS/(2.7*f))
            for j in range(rng.integers(interval), len(x), interval):
                length = min(len(ring), len(x)-j)
                x[j:j+length] += rng.uniform(0.9, 2.5)*ring[:length]
        rows.append(x)
    return np.asarray(rows, dtype=np.float32), labels
