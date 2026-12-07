# IMPORTANDO AS BIBLIOTECAS 

import pandas as pd

#-----------------------------#

# CRIANDO MEU DATAFRAME

caminho = r"dados\tab_imdb.csv"

df = pd.read_csv(caminho, sep=",")

#-------------------------------#
# IMPRIMINDO AS 5 PRIMEIRAS LINHAS DF

print(df.head())