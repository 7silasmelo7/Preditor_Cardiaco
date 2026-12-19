import pickle
from pathlib import Path
import joblib
import pandas as pd
from model.preprocessador import PreProcessador


class Model:
    @staticmethod
    def carrega_modelo(path: str | Path):
        """Carrega um modelo serializado (.pkl) via joblib (com fallback para pickle)."""
        caminho = Path(path)
        if not caminho.is_absolute():
            # Resolve relativo à pasta api/ caso o pytest seja executado da raiz do repositório
            base_dir = Path(__file__).resolve().parent.parent
            candidato = base_dir / caminho
            if candidato.exists():
                caminho = candidato

        try:
            return joblib.load(caminho)
        except Exception:
            with open(caminho, "rb") as file:
                return pickle.load(file)


class ModeloCardiaco:
    def __init__(self, preprocessador: PreProcessador | None = None):
        self.preprocessador = preprocessador or PreProcessador()
        self.pipeline = self.preprocessador.modelo

    def prever(self, dados: dict | pd.DataFrame) -> list[int]:
        X_prep = self.preprocessador.preparar_entrada(dados)
        predicoes = self.pipeline.predict(X_prep)
        return [int(val) for val in predicoes]