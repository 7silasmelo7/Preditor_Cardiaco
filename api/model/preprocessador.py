from pathlib import Path
import joblib
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_PIPELINE_PATH = (
    BASE_DIR.parent / "MachineLearning" / "models" / "pipeline_cardiaco.pkl"
)


class PreProcessador:
    def __init__(self, caminho_modelo: Path | str | None = None):
        caminho = (
            Path(caminho_modelo)
            if caminho_modelo is not None
            else DEFAULT_PIPELINE_PATH
        )
        self.modelo = joblib.load(caminho)

    def preparar_entrada(self, dados: dict | pd.DataFrame) -> pd.DataFrame:
        if isinstance(dados, dict):
            df = pd.DataFrame([dados])
        else:
            df = dados.copy()

        # Alinha às colunas usadas no treino, quando disponíveis no estimador
        if hasattr(self.modelo, "feature_names_in_"):
            colunas_esperadas = list(self.modelo.feature_names_in_)
            faltantes = [c for c in colunas_esperadas if c not in df.columns]
            if faltantes:
                raise ValueError(f"Colunas ausentes na entrada: {faltantes}")
            df = df[colunas_esperadas]

        return df