# MVP — Previsão de Doença Arterial Coronariana

Aplicação de apoio à classificação de **doença arterial coronariana (DAC)** construída a partir do problema clínico e das variáveis consolidadas no estudo de **Detrano et al. (1989)**, integrando um pipeline de **Machine Learning**, uma **API** e uma **interface estática** para consulta e registro de pacientes.

## Fundamentação Científica (Artigo de Referência)

* **Título:** *International application of a new probability algorithm for the diagnosis of coronary artery disease*
* **Autores:** Robert C. Detrano, András Jánosi, Walter Steinbrunn, Matthias Emil Pfisterer, Johann-Jakob Schmid, Sarbjit Sandhu, Kern H. Guppy, Stella Lee e Victor F. Froelicher
* **Periódico:** *The American Journal of Cardiology*, 1989, Vol. 64(5), pp. 304–310 (DOI: `10.1016/0002-9149(89)90524-9`)
* **Link (Semantic Scholar):** [Detrano et al., 1989](https://www.semanticscholar.org/paper/International-application-of-a-new-probability-for-Detrano-J%C3%A1nosi/a7d714f8f87bfc41351eb5ae1e5472f0ebbe0574)

### Principais conclusões do estudo aplicadas ao contexto do MVP
* O estudo avaliou algoritmos probabilísticos/discriminantes para estimar a probabilidade de doença arterial coronariana em pacientes com síndromes de dor torácica e prevalência intermediária da doença.
* As conclusões do artigo indicam que estimativas de probabilidade derivadas de modelos formais são confiáveis e clinicamente úteis quando aplicadas a populações com dor torácica e prevalência intermediária, servindo como apoio à decisão clínica (por exemplo, na triagem e na indicação de exames mais invasivos/detalhados).
* No contexto deste MVP, o modelo de aprendizado de máquina atua como ferramenta computacional exploratória e educacional sobre variáveis clínicas e de exames associadas ao problema, sem substituir julgamento ou diagnóstico médico.

## Estrutura do Projeto

```text
```text
mvp_doenca_cardiaca/
├── api/
│   ├── .pytest_cache/
│   │   ├── v/
│   │   │   └── cache/
│   │   │       ├── lastfailed
│   │   │       ├── nodeids
│   │   │       └── stepwise
│   │   ├── .gitignore
│   │   ├── CACHEDIR.TAG
│   │   └── README.md
│   ├── database/
│   │   └── db.sqlite3
│   ├── MachineLearning/
│   │   ├── data/
│   │   │   └── test_dataset_cardiaco.csv
│   │   ├── models/
│   │   │   └── pipeline_cardiaco.pkl
│   │   └── notebooks/
│   │       ├── Doença_cardíaca.ipynb
│   │       └── doença_cardíaca.py
│   ├── model/
│   │   ├── __init__.py
│   │   ├── avaliador.py
│   │   ├── base.py
│   │   ├── modelo.py
│   │   ├── paciente.py
│   │   ├── pipeline.py
│   │   └── preprocessador.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── error_schema.py
│   │   └── paciente_schema.py
│   ├── app.py
│   ├── requirements.txt
│   └── test_modelos.py
├── front/
│   ├── index.html
│   ├── scripts.js
│   └── styles.css
└── README.md
```

```


## Pipeline de Machine Learning

1. **Preparação e binarização do alvo**: separação das variáveis preditoras (`X`) e conversão do alvo em classificação binária (`y`, com presença vs. ausência de doença cardíaca), utilizando divisão *holdout* estratificada (`80%` treino / `20%` teste, `seed = 7`) e validação cruzada estratificada (`StratifiedKFold`, `10` partições, `scoring = 'accuracy'`).
2. **Comparação de modelos e escalas**: avaliação de **KNN**, **CART**, **Naive Bayes** e **SVM** em dados originais, padronizados (`StandardScaler`) e normalizados (`MinMaxScaler`) dentro de `Pipeline` para evitar *data leakage*.
3. **Tuning do KNN**: busca em grade (`GridSearchCV`) variando `n_neighbors` (valores ímpares de `1` a `21`) e `metric` (`euclidean`, `manhattan` e `minkowski`).
4. **Avaliação, reajuste e simulação**: avaliação do modelo selecionado no conjunto de teste (`X_test`, `y_test`), reajuste em todo o dataset (`X`, `y`) e geração de registros sintéticos dentro dos limites observados para testar o pré-processamento e a inferência.

## Como Executar

### 1. Ambiente e dependências
Ative o ambiente virtual (`.venv`) e instale as dependências listadas em `api/requirements.txt`.

### 1.1. Ambiente virtual

```
.venv\Scripts\activate
```
### 1.2. Dependências

```
pip install -r requirements.txt
```


### 2. Testes com `pytest`
Na pasta `api/`, execute `pytest -v` para validar o carregamento do dataset de teste, o pipeline/modelo e as métricas de avaliação.

### 2.1. API
```
cd api
```
### 2.2. PYTEST
```
pytest -v
```


### 3. API e Interface Estática
Inicie a API em `http://127.0.0.1:5000` (`api/app.py`) e abra `api/front/index.html` no navegador para testar `/health`, enviar consultas a `/predict` e acompanhar os registros em `/pacientes`.

### 3.1. Ativar API
```
python app.py
```

## Aviso Legal e Clínico

Este projeto é um **MVP educacional/demonstrativo**. As previsões geradas não constituem diagnóstico médico e não devem ser usadas isoladamente para decisões clínicas ou de tratamento.