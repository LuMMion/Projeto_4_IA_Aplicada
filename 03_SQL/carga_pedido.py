from sqlalchemy import create_engine

server = "localhost\\SQLEXPRESS"
database = "Projeto4_IA_Aplicada"

connection_string = (
    f"mssql+pyodbc://@{server}/{database}"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

engine = create_engine(connection_string)

print(type(engine))


import pandas as pd

df_pedido = pd.read_csv(
    r"C:\Users\lmmio\Projeto_4_IA_Aplicada\02_Dados_Brutos\olist_orders_dataset.csv"
)

print("Shape:")
print(df_pedido.shape)

print("\nPrimeiras linhas:")
print(df_pedido.head())

print("\nNulos:")
print(df_pedido.isnull().sum())

print("\nPedidos únicos:")
print(df_pedido["order_id"].nunique())

print("\nCustomer ID únicos:")
print(df_pedido["customer_id"].nunique())

print(df_pedido["order_status"].value_counts())

df_cliente = pd.read_csv(
    r"C:\Users\lmmio\Projeto_4_IA_Aplicada\02_Dados_Brutos\olist_customers_dataset.csv"
)

df_cliente_rel = df_cliente[
    ["customer_id", "customer_unique_id"]
]

df_pedido_merge = df_pedido.merge(
    df_cliente_rel,
    how="left",
    on="customer_id"
)

print(df_pedido_merge.shape)

print(
    df_pedido_merge["customer_unique_id"]
    .isnull()
    .sum()
)


print(df_pedido_merge.shape)

print("\nNulos customer_unique_id:")
print(
    df_pedido_merge["customer_unique_id"]
    .isnull()
    .sum()
)

print("\nPedidos por cliente:")
print(
    df_pedido_merge["customer_unique_id"]
    .value_counts()
    .head(10)
)

print(df_pedido_merge.columns)

df_pedido_final = df_pedido_merge.copy()
print(df_pedido_final.info())

colunas_data = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for coluna in colunas_data:
    df_pedido_final[coluna] = pd.to_datetime(
        df_pedido_final[coluna],
        errors="coerce"
    )

print(df_pedido_final.info())

print(df_pedido_final.shape)

print(df_pedido_final["order_id"].nunique())

df_pedido_final.to_sql(
    name="PEDIDO",
    con=engine,
    schema="negocio",
    if_exists="append",
    index=False
)



df_pedido_final.to_sql(
    name="PEDIDO",
    con=engine,
    schema="negocio",
    if_exists="append",
    index=False
)

print("✅ PEDIDO carregada com sucesso!")