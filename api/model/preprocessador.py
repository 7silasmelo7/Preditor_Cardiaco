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

        df = df.drop(columns=["name"], errors="ignore")

        if hasattr(self.modelo, "feature_names_in_"):
            colunas_esperadas = list(self.modelo.feature_names_in_)
            faltantes = [c for c in colunas_esperadas if c not in df.columns]
            if faltantes:
                raise ValueError(f"Colunas ausentes na entrada: {faltantes}")
            df = df[colunas_esperadas].copy()

        # Garante que nenhuma feature vire string como 'silas melo' no SimpleImputer
        for col in df.columns:
            if pd.api.types.is_object_dtype(df[col]) or pd.api.types.is_string_dtype(df[col]):
                convertida = pd.to_numeric(df[col], errors="coerce")
                if convertida.isna().any() and df[col].notna().any():
                    raise ValueError(
                        f"Valor não numérico na coluna '{col}': {df[col].iloc[0]!r}"
                    )
                df[col] = convertida

        return df