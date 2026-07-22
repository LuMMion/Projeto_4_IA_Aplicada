from sqlalchemy import create_engine

server = "localhost\\SQLEXPRESS"
database = "Projeto4_IA_Aplicada"

connection_string = (
    f"mssql+pyodbc://@{server}/{database}"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

engine = create_engine(connection_string)

with engine.connect() as conn:
    print("✅ Conexão realizada com sucesso!")


import pandas as pd

arquivo = r"C:\Users\lmmio\Projeto_4_IA_Aplicada\02_Dados_Brutos\product_category_name_translation.csv"

df = pd.read_csv(arquivo)

print(df.head())

print("\n")

print(df.shape)

import pandas as pd
from sqlalchemy import create_engine

# ==========================
# Conexão SQL Server
# ==========================

server = "localhost\\SQLEXPRESS"
database = "Projeto4_IA_Aplicada"

connection_string = (
    f"mssql+pyodbc://@{server}/{database}"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

engine = create_engine(connection_string)

# ==========================
# Leitura CSV
# ==========================

arquivo = r"C:\Users\lmmio\Projeto_4_IA_Aplicada\02_Dados_Brutos\product_category_name_translation.csv"

df = pd.read_csv(arquivo)

print("Quantidade de registros:")
print(df.shape)

print("\nPrimeiras linhas:")
print(df.head())

# ==========================
# Carga SQL Server
# ==========================

df.to_sql(
    name="CATEGORIA_PRODUTO",
    con=engine,
    schema="negocio",
    if_exists="append",
    index=False
)

print("\n✅ Carga realizada com sucesso!")