from sqlalchemy import create_engine
connection_string = (
    "mssql+pyodbc://@localhost\\SQLEXPRESS/Projeto4_IA_Aplicada"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

engine = create_engine(connection_string)


import pandas as pd

df_item = pd.read_csv(
    r"C:\Users\lmmio\Projeto_4_IA_Aplicada\02_Dados_Brutos\olist_order_items_dataset.csv"
)

print("Shape:")
print(df_item.shape)

print("\nPrimeiras linhas:")
print(df_item.head())

print("\nNulos:")
print(df_item.isnull().sum())

print("\nColunas:")
print(df_item.columns)

print(df_item.shape)

print("\nPedidos únicos:")
print(df_item["order_id"].nunique())

print("\nProdutos únicos:")
print(df_item["product_id"].nunique())

print("\nVendedores únicos:")
print(df_item["seller_id"].nunique())



duplicados = df_item.duplicated(
    subset=["order_id", "order_item_id"]
).sum()

print("\nDuplicados PK candidata:")
print(duplicados)

print(df_item["order_item_id"].value_counts().head(10))

print(df_item.info())
print(df_item.dtypes)

df_item["shipping_limit_date"] = pd.to_datetime(
    df_item["shipping_limit_date"]
)

print(df_item.info())

print(df_item.shape)

df_item.to_sql(
    name="ITEM_PEDIDO",
    con=engine,
    schema="negocio",
    if_exists="append",
    index=False
)

print("✅ ITEM_PEDIDO carregada com sucesso!")