import pandas as pd

df_pagamento = pd.read_csv(
    r"C:\Users\lmmio\Projeto_4_IA_Aplicada\02_Dados_Brutos\olist_order_payments_dataset.csv"
)

print("Shape:")
print(df_pagamento.shape)

print("\nPrimeiras linhas:")
print(df_pagamento.head())

print("\nNulos:")
print(df_pagamento.isnull().sum())

print("\nColunas:")
print(df_pagamento.columns)

print("\nInfo:")
print(df_pagamento.info())



print("\nPedidos únicos:")
print(df_pagamento["order_id"].nunique())

duplicados = df_pagamento.duplicated(
    subset=["order_id", "payment_sequential"]
).sum()

print("\nDuplicados PK candidata:")
print(duplicados)

print("\nPayment Sequential:")
print(
    df_pagamento["payment_sequential"]
    .value_counts()
    .sort_index()
    .head(15)
)

print(
    df_pagamento["payment_type"]
    .value_counts()
)

print(df_pagamento["payment_installments"].describe())

print(
    df_pagamento[
        df_pagamento["payment_installments"] == 0
    ].head()
)

print(
    df_pagamento[
        df_pagamento["payment_installments"] == 0
    ].shape
)

pd.set_option('display.max_columns', None)

df_pagamento[
    df_pagamento["payment_installments"] == 0
]

print(
    df_pagamento[
        df_pagamento["payment_installments"] == 0
    ].to_string()
)

pd.set_option('display.max_columns', None)

print(
    df_pagamento[
        df_pagamento["payment_installments"] == 0
    ]
)


from sqlalchemy import create_engine
connection_string = (
    "mssql+pyodbc://@localhost\\SQLEXPRESS/Projeto4_IA_Aplicada"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

engine = create_engine(connection_string)

df_pagamento.to_sql(
    name="PAGAMENTO",
    con=engine,
    schema="negocio",
    if_exists="append",
    index=False
)

print("✅ PAGAMENTO carregada com sucesso!")
