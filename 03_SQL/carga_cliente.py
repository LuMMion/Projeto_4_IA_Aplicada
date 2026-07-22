import pandas as pd

df_cliente = pd.read_csv(
    r"C:\Users\lmmio\Projeto_4_IA_Aplicada\02_Dados_Brutos\olist_customers_dataset.csv"
)

print("Shape:")
print(df_cliente.shape)

print("\n")

print("Primeiras linhas:")
print(df_cliente.head())

print("\n")

print("Nulos:")
print(df_cliente.isnull().sum())

print("\n")

print("Customer ID únicos:")
print(df_cliente["customer_id"].nunique())

print("\n")

print("Customer Unique ID únicos:")
print(df_cliente["customer_unique_id"].nunique())

clientes_repetidos = (
    df_cliente
    .groupby("customer_unique_id")
    .agg(
        qtd_customer_id=("customer_id", "nunique")
    )
)

print(
    clientes_repetidos["qtd_customer_id"]
    .value_counts()
    .sort_index()
)

df_cliente.shape

df_cliente.drop_duplicates(
    subset=["customer_unique_id"]
).shape

print("\nShape original:")
print(df_cliente.shape)

df_cliente_final = df_cliente.drop_duplicates(
    subset=["customer_unique_id"]
)

print("\nShape após deduplicação:")
print(df_cliente_final.shape)

from sqlalchemy import create_engine

server = "localhost\\SQLEXPRESS"
database = "Projeto4_IA_Aplicada"

connection_string = (
    f"mssql+pyodbc://@{server}/{database}"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

engine = create_engine(connection_string)

df_cliente_final = df_cliente.drop_duplicates(
    subset=["customer_unique_id"]
)

df_cliente_final.to_sql(
    name="CLIENTE",
    con=engine,
    schema="negocio",
    if_exists="append",
    index=False
)

print("✅ CLIENTE carregada com sucesso!")