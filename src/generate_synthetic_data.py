"""Generate reproducible synthetic warehouse telemetry."""
from pathlib import Path
import numpy as np
import pandas as pd


def generate_data(n_rows=5000, random_state=42):
    rng = np.random.default_rng(random_state)
    services = np.array(["WMS", "Integration", "Message Queue", "RF Service", "Batch"])
    service = rng.choice(services, n_rows, p=[.30, .25, .18, .17, .10])
    cpu = np.clip(rng.normal(58, 17, n_rows), 5, 100)
    memory = np.clip(rng.normal(62, 15, n_rows), 10, 100)
    latency = np.maximum(5, rng.lognormal(np.log(180), .55, n_rows))
    error = np.clip(rng.beta(1.2, 35, n_rows), 0, 1)
    queue = rng.poisson(18, n_rows)
    sync = rng.gamma(2, 12, n_rows)

    stress = rng.random(n_rows) < .12
    cpu[stress] = np.clip(cpu[stress] + rng.normal(25, 8, stress.sum()), 0, 100)
    latency[stress] *= rng.uniform(2, 4.5, stress.sum())
    error[stress] = np.clip(error[stress] + rng.uniform(.03, .18, stress.sum()), 0, 1)
    queue[stress] += rng.poisson(45, stress.sum())
    sync[stress] += rng.gamma(3, 20, stress.sum())

    incident = ((latency > 500) | (error > .08) | (cpu > 88) |
                (queue > 65) | (sync > 100)).astype(int)
    flip = rng.random(n_rows) < .015
    incident[flip] = 1 - incident[flip]

    return pd.DataFrame({
        "timestamp": pd.date_range("2025-01-01", periods=n_rows, freq="5min"),
        "service": service,
        "cpu_utilization_pct": cpu.round(2),
        "memory_utilization_pct": memory.round(2),
        "response_latency_ms": latency.round(2),
        "error_rate": error.round(4),
        "queue_depth": queue,
        "inventory_sync_delay_sec": sync.round(2),
        "incident": incident,
    })


if __name__ == "__main__":
    output = Path(__file__).resolve().parents[1] / "data/raw/warehouse_telemetry_synthetic.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    generate_data().to_csv(output, index=False)
    print(f"Created {output}")
