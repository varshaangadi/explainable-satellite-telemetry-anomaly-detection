import numpy as np
import pandas as pd

FEATURE_COLUMNS = [
    "duration",
    "len",
    "mean",
    "var",
    "std",
    "kurtosis",
    "skew",
    "n_peaks",
    "smooth10_n_peaks",
    "smooth20_n_peaks",
    "diff_peaks",
    "diff2_peaks",
    "diff_var",
    "diff2_var",
    "gaps_squared",
    "len_weighted",
    "var_div_duration",
    "var_div_len",
]


class StatisticalBaseline:

    def __init__(self):
        self.mean_ = None
        self.std_ = None

    def fit(self, train_fragments):
        nominal = train_fragments[train_fragments["anomaly"] == 0]

        self.mean_ = nominal[FEATURE_COLUMNS].mean()
        self.std_ = nominal[FEATURE_COLUMNS].std(ddof=0)
        self.std_ = self.std_.replace(0, np.nan)
        return self

    def score(self, fragments):
        X = fragments[FEATURE_COLUMNS]

        z_scores = (X - self.mean_) / self.std_
        z_scores = z_scores.fillna(0)
        absolute_z_scores = z_scores.abs()

        anomaly_scores = absolute_z_scores.max(axis=1)

        return anomaly_scores

    def __init__(self):
        self.mean_ = None
        self.std_ = None
        self.threshold_ = None

    def calibrate_threshold(self, train_fragments, quantile=0.99):
        nominal = train_fragments[train_fragments["anomaly"] == 0]

        nominal_scores = self.score(nominal)

        self.threshold_ = np.quantile(nominal_scores, quantile)

        return self.threshold_

    def predict(self, fragments):
        if self.threshold_ is None:
            raise ValueError("Threshold has not been calibrated.")

        scores = self.score(fragments)

        predictions = (scores > self.threshold_).astype(int)

        return predictions
