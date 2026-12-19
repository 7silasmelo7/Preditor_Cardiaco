from pathlib import Path
import pandas as pd


class Carregador:
    @staticmethod
    def carregar_dados(url: str | Path, atributos: list[str] | None = None) -> pd.DataFrame:
        """
        Carrega o dataset CSV a partir de um caminho local ou URL.
        Trata automaticamente arquivos que já possuem linha de cabeçalho
        (como test_dataset_cardiaco.csv) sem duplicar o header nos dados.
        """
        caminho = Path(url)
        if not str(url).startswith(("http://", "https://")) and not caminho.is_absolute():
            base_dir = Path(__file__).resolve().parent.parent
            candidato = base_dir / caminho
            if candidato.exists():
                caminho = candidato

        fonte = url if str(url).startswith(("http://", "https://")) else caminho

        # Lê as primeiras linhas para detectar se o CSV já possui cabeçalho textual
        amostra = pd.read_csv(fonte, nrows=1)
        primeira_coluna = str(amostra.columns[0]).strip().lower()

        if primeira_coluna == "age" or (atributos and primeira_coluna == str(atributos[0]).lower()):
            df = pd.read_csv(fonte)
            if atributos and len(atributos) == df.shape[1]:
                df.columns = atributos
            return df

        return pd.read_csv(fonte, names=atributos)