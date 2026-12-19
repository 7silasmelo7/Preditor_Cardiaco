from pathlib import Path
import joblib


class Pipeline:
    @staticmethod
    def carrega_pipeline(path: str | Path):
        """Carrega um pipeline serializado (.pkl) via joblib."""
        caminho = Path(path)
        if not caminho.is_absolute():
            # Resolve relativo à pasta api/ caso o pytest seja executado da raiz do projeto
            base_dir = Path(__file__).resolve().parent.parent
            candidato = base_dir / caminho
            if candidato.exists():
                caminho = candidato

        with open(caminho, "rb") as file:
            pipeline = joblib.load(file)
        return pipeline


# Alias de retrocompatibilidade caso algum módulo importe PipelineLoader
PipelineLoader = Pipeline