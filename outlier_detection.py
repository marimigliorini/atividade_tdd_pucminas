import numpy as np

def detect_outliers_iqr(data):
    clean = [x for x in data if np.isfinite(x)]
    if not clean:
        return []
    q1, q3 = np.percentile(clean, [25, 75])
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    return [x for x in clean if x < lower or x > upper]
