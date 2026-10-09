# Uma árvore de decisão aprende uma sequência de perguntas do tipo "sim/não" sobre as features, dividindo o dataset em grupos cada vez mais "puros" (com uma classe predominante) até chegar a uma decisão final (folha da árvore).

import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

df = pd.read_csv('Pandas/datasets/diabetes_prediction_dataset.csv')

# Separação dos dados de entrada e saída
X = df.drop(columns='diabetes')
y = df['diabetes']

# Divisão entre treino e teste (80/20)
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.2, random_state=42
)

modelo_arvore = DecisionTreeClassifier(max_depth=5, random_state=42)
modelo_arvore.fit(X_treino, y_treino)


