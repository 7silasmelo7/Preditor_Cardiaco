from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score


class Avaliador:
    @staticmethod
    def avaliar(model_ou_y_true, X_ou_y_pred, Y_test=None):
        """
        Avalia o desempenho do modelo.
        - Se Y_test for informado: executa model.predict(X_test) e retorna a acurácia (float),
          seguindo o padrão do template test_modelos1.py.
        - Caso contrário: compara (y_true, y_pred) e retorna um dicionário com accuracy,
          precision, recall e f1.
        """
        if Y_test is not None:
            predicoes = model_ou_y_true.predict(X_ou_y_pred)
            y_true_bin = [1 if int(v) > 0 else 0 for v in Y_test]
            y_pred_bin = [1 if int(v) > 0 else 0 for v in predicoes]
            return float(accuracy_score(y_true_bin, y_pred_bin))

        y_true_bin = [1 if int(v) > 0 else 0 for v in model_ou_y_true]
        y_pred_bin = [1 if int(v) > 0 else 0 for v in X_ou_y_pred]

        return {
            "accuracy": float(accuracy_score(y_true_bin, y_pred_bin)),
            "precision": float(precision_score(y_true_bin, y_pred_bin, zero_division=0)),
            "recall": float(recall_score(y_true_bin, y_pred_bin, zero_division=0)),
            "f1": float(f1_score(y_true_bin, y_pred_bin, zero_division=0)),
        }