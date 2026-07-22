import pandas as pd

df_avaliacao = pd.read_csv(
    r"C:\Users\lmmio\Projeto_4_IA_Aplicada\02_Dados_Brutos\olist_order_reviews_dataset.csv"
)

print("Shape:")
print(df_avaliacao.shape)

print("\nPrimeiras linhas:")
print(df_avaliacao.head())

print("\nNulos:")
print(df_avaliacao.isnull().sum())

print("\nColunas:")
print(df_avaliacao.columns)

print("\nInfo:")
print(df_avaliacao.info())

print(df_avaliacao["review_id"].nunique())
print(df_avaliacao["order_id"].nunique())
print(
    df_avaliacao.duplicated(
        subset=["review_id"]
    ).sum()
)
print(
    df_avaliacao.duplicated(
        subset=["order_id"]
    ).sum()
)

print(
    df_avaliacao[
        df_avaliacao["review_id"].duplicated(keep=False)
    ]
    .sort_values("review_id")
    .head(20)
    .to_string()
)

print(
    df_avaliacao[
        df_avaliacao["order_id"].duplicated(keep=False)
    ]
    .sort_values("order_id")
    .head(20)
    .to_string()
)

print(
    df_avaliacao.duplicated(
        subset=["review_id","order_id"]
    ).sum()
)

df_avaliacao["review_creation_date"] = pd.to_datetime(
    df_avaliacao["review_creation_date"]
)

df_avaliacao["review_answer_timestamp"] = pd.to_datetime(
    df_avaliacao["review_answer_timestamp"]
)

print(df_avaliacao.info())

print(
    df_avaliacao.duplicated(
        subset=["review_id", "order_id"]
    ).sum()
)

print(df_avaliacao["review_score"].value_counts().sort_index())

from sqlalchemy import create_engine
connection_string = (
    "mssql+pyodbc://@localhost\\SQLEXPRESS/Projeto4_IA_Aplicada"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

engine = create_engine(connection_string)

print(df_avaliacao.shape)


df_avaliacao.to_sql(
    name="AVALIACAO",
    con=engine,
    schema="negocio",
    if_exists="append",
    index=False
)

print("✅ AVALIACAO carregada com sucesso!")