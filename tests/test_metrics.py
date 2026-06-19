import pandas as pd
import numpy as np

from failsafe.metrics import gwet_ac1_binary, confusion_from_predictions
from confine.policy import confine_policy


def test_gwet_perfect_agreement():
    labels = np.array([[1,1,1], [0,0,0], [1,1,1]])
    assert gwet_ac1_binary(labels) > 0.99


def test_confusion_metrics():
    df = pd.DataFrame({"human_majority": [1,1,0,0], "claude_verdict": [1,0,1,0], "claude_defer": [0,0,0,0]})
    out = confusion_from_predictions(df)
    assert out["TP"] == 1
    assert out["FN"] == 1
    assert out["FP"] == 1
    assert out["TN"] == 1


def test_confine_defer():
    reliability = {"1.1": {"p_fn": 0.2, "p_fp": 0.1}}
    out = confine_policy(0.75, ["1.1"], threshold=0.8, reliability=reliability)
    assert out["action"] == "defer"
