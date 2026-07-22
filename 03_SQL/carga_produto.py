import pandas as pd

# Produtos
df_produto = pd.read_csv(
    r"C:\Users\lmmio\Projeto_4_IA_Aplicada\02_Dados_Brutos\olist_products_dataset.csv"
)

print("Produtos:")
print(df_produto.shape)

print(df_produto.head())

print("\n")

# Categorias
df_categoria = pd.read_csv(
    r"C:\Users\lmmio\Projeto_4_IA_Aplicada\02_Dados_Brutos\product_category_name_translation.csv"
)

print("Categorias:")
print(df_categoria.shape)

print(df_categoria.head())

print("\nValores nulos:")
print(df_produto.isnull().sum())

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
# Produtos CSV
# ==========================

df_produto = pd.read_csv(
    r"C:\Users\lmmio\Projeto_4_IA_Aplicada\02_Dados_Brutos\olist_products_dataset.csv"
)

# ==========================
# Categorias SQL Server
# ==========================

query = """
SELECT
    categoria_id,
    product_category_name
FROM negocio.CATEGORIA_PRODUTO
"""

df_categoria = pd.read_sql(query, engine)

print("Produtos:", df_produto.shape)
print("Categorias:", df_categoria.shape)

# ==========================
# Merge
# ==========================

df_produto_merge = df_produto.merge(
    df_categoria,
    how="left",
    on="product_category_name"
)

print("\nResultado Merge:")
print(df_produto_merge.shape)

print("\nCategorias sem correspondência:")
print(df_produto_merge["categoria_id"].isnull().sum())

print("\nPrimeiras linhas:")
print(
    df_produto_merge[
        ["product_id", "product_category_name", "categoria_id"]
    ].head()
)

sem_categoria = df_produto_merge[
    df_produto_merge["categoria_id"].isnull()
]

print(
    sem_categoria["product_category_name"]
    .value_counts(dropna=False)
)

# ==========================
# Seleção final
# ==========================

df_produto_final = df_produto_merge[
    [
        "product_id",
        "categoria_id",
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]
]

print(df_produto_final.shape)

df_produto_final.to_sql(
    name="PRODUTO",
    con=engine,
    schema="negocio",
    if_exists="append",
    index=False
)

print("✅ PRODUTO carregada com sucesso!")