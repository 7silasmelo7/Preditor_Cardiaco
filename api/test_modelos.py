from model import *

# To run: pytest -v test_modelos.py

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
# O nome do método a ser testado necessita começar com "test_"
def test_modelo_cardiaco():
    # Importando pipeline de Doença Cardíaca
    pipeline_path = './MachineLearning/pipelines/pipeline_cardiaco.pkl'
    modelo_cardiaco = pipeline.carrega_pipeline(pipeline_path)

    # Obtendo as métricas do modelo cardíaco
    acuracia_cardiaco = avaliador.avaliar(modelo_cardiaco, X, y)

    # Testando as métricas do modelo cardíaco
    # Modifique as métricas de acordo com seus requisitos
    assert acuracia_cardiaco >= 0.83
    # assert recall_cardiaco >= 0.5
    # assert precisao_cardiaco >= 0.5
    # assert f1_cardiaco >= 0.5