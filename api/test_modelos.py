from model import *

# To run: pytest -v -s test_modelos.py

# Instanciação das Classes
carregador = Carregador()
modelo = Model()
avaliador = Avaliador()
pipeline = Pipeline()

# Parâmetros
url_dados = "./MachineLearning/data/test_dataset_cardiaco.csv"
colunas = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal', 'num']

# Carga dos dados
dataset = carregador.carregar_dados(url_dados, colunas)
array = dataset.values
X = array[:, 0:-1]
y = (array[:, -1] > 0).astype(int)

# Método para testar pipeline de Doença Cardíaca a partir do arquivo correspondente
def test_modelo_cardiaco():
    pipelines = {
        "Pipeline Cardíaco (Final)": "./MachineLearning/pipelines/pipeline_cardiaco.pkl",
        # Se tiver exportado outros pipelines para essa pasta, basta descomentar abaixo:
        # "Pipeline Original": "./MachineLearning/pipelines/pipeline_orig.pkl",
        # "Pipeline Padronizado": "./MachineLearning/pipelines/pipeline_padr.pkl",
        # "Pipeline Normalizado": "./MachineLearning/pipelines/pipeline_norm.pkl",
    }

    print("\n================ RESULTADOS DOS PIPELINES ================")
    for nome, pipeline_path in pipelines.items():
        modelo_cardiaco = pipeline.carrega_pipeline(pipeline_path)
        acuracia_cardiaco = avaliador.avaliar(modelo_cardiaco, X, y)

        print(f"{nome:<28} -> Acurácia: {acuracia_cardiaco * 100:.2f}%")

        assert acuracia_cardiaco >= 0.83
    print("==========================================================")