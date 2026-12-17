from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score


class Avaliador:
    @staticmethod
    def avaliar(y_true, y_pred) -> dict[str, float]:
        y_true_bin = [1 if int(v) > 0 else 0 for v in y_true]
        y_pred_bin = [1 if int(v) > 0 else 0 for v in y_pred]

        return {
            "accuracy": float(accuracy_score(y_true_bin, y_pred_bin)),
            "precision": float(precision_score(y_true_bin, y_pred_bin, zero_division=0)),
            "recall": float(recall_score(y_true_bin, y_pred_bin, zero_division=0)),
            "f1": float(f1_score(y_true_bin, y_pred_bin, zero_division=0)),
        }