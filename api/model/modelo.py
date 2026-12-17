import pandas as pd
from model.preprocessador import PreProcessador


class ModeloCardiaco:
    def __init__(self, preprocessador: PreProcessador | None = None):
        self.preprocessador = preprocessador or PreProcessador()
        self.pipeline = self.preprocessador.modelo

    def prever(self, dados: dict | pd.DataFrame) -> list[int]:
        X_prep = self.preprocessador.preparar_entrada(dados)
        predicoes = self.pipeline.predict(X_prep)
        return [int(val) for val in predicoes]