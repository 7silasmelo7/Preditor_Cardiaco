from pathlib import Path
import pandas as pd
import pytest

from model.avaliador import Avaliador
from model.modelo import ModeloCardiaco

BASE_DIR = Path(__file__).resolve().parent
TEST_DATA_PATH = BASE_DIR / "MachineLearning" / "data" / "test_dataset_cardiaco.csv"


@pytest.fixture
def dataset_teste():
    assert TEST_DATA_PATH.exists(), f"Arquivo de teste não encontrado: {TEST_DATA_PATH}"
    df = pd.read_csv(TEST_DATA_PATH)
    alvo_col = "num" if "num" in df.columns else "target"
    assert alvo_col in df.columns, "Coluna alvo ('num' ou 'target') não encontrada no dataset de teste."
    y_true = (df[alvo_col] > 0).astype(int)
    X_test = df.drop(columns=[alvo_col])
    return X_test, y_true


def test_modelo_cardiaco_metricas(dataset_teste):
    X_test, y_true = dataset_teste
    modelo = ModeloCardiaco()
    y_pred = modelo.prever(X_test)

    assert len(y_pred) == len(y_true)
    assert set(y_pred).issubset({0, 1})

    metricas = Avaliador.avaliar(y_true, y_pred)
    for chave in ("accuracy", "precision", "recall", "f1"):
        assert chave in metricas
        assert 0.0 <= metricas[chave] <= 1.0

    # Limiar mínimo de sanidade para o modelo treinado
    assert metricas["accuracy"] >= 0.70