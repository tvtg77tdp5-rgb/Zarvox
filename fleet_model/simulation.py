import random
import statistics
from dataclasses import dataclass

from .vessels import ACTIVE_STATUSES


@dataclass(frozen=True)
class AvailabilityResult:
    trials: int
    mean: float
    stdev: float
    p05: float
    p50: float
    p95: float
    min_available: int
    max_available: int


def simulate_availability(vessels, trials: int = 10000, seed: int | None = None) -> AvailabilityResult:
    if trials <= 0:
        raise ValueError("trials must be positive")
    deployable = [v for v in vessels if v.status in ACTIVE_STATUSES]
    rng = random.Random(seed)
    counts = [
        sum(1 for v in deployable if rng.random() < v.readiness)
        for _ in range(trials)
    ]
    counts_sorted = sorted(counts)

    def percentile(p: float) -> float:
        idx = min(len(counts_sorted) - 1, max(0, int(round(p * (len(counts_sorted) - 1)))))
        return float(counts_sorted[idx])

    return AvailabilityResult(
        trials=trials,
        mean=statistics.fmean(counts),
        stdev=statistics.stdev(counts) if trials > 1 else 0.0,
        p05=percentile(0.05),
        p50=percentile(0.50),
        p95=percentile(0.95),
        min_available=counts_sorted[0],
        max_available=counts_sorted[-1],
    )
