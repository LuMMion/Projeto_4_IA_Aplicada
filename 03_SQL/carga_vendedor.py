
from sqlalchemy import create_engine
connection_string = (
    "mssql+pyodbc://@localhost\\SQLEXPRESS/Projeto4_IA_Aplicada"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

engine = create_engine(connection_string)


import pandas as pd

df_vendedor = pd.read_csv(
    r"C:\Users\lmmio\Projeto_4_IA_Aplicada\02_Dados_Brutos\olist_sellers_dataset.csv"
)

print("Shape:")
print(df_vendedor.shape)

print("\nPrimeiras linhas:")
print(df_vendedor.head())

print("\nNulos:")
print(df_vendedor.isnull().sum())

print("\nColunas:")
print(df_vendedor.columns)

print("\nInfo:")
print(df_vendedor.info())

print("\nVendedores únicos:")
print(df_vendedor["seller_id"].nunique())

print("\nDuplicados:")
print(df_vendedor["seller_id"].duplicated().sum())

print(df_vendedor.shape)

df_vendedor.to_sql(
    name="VENDEDOR",
    con=engine,
    schema="negocio",
    if_exists="append",
    index=False
)

print("✅ VENDEDOR carregada com sucesso!")