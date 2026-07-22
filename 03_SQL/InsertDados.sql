CREATE DATABASE Projeto4_IA_Aplicada;
GO

USE Projeto4_IA_Aplicada;
GO

SELECT DB_NAME() AS BancoAtual;
GO

CREATE SCHEMA negocio;
GO

SELECT name
FROM sys.schemas
ORDER BY name;

USE Projeto4_IA_Aplicada;
GO

CREATE TABLE negocio.CATEGORIA_PRODUTO
(
    categoria_id INT IDENTITY(1,1) PRIMARY KEY,
    product_category_name VARCHAR(100) NOT NULL,
    product_category_name_english VARCHAR(100) NOT NULL
);
GO



CREATE TABLE negocio.PRODUTO
(
    product_id VARCHAR(50) PRIMARY KEY,

    categoria_id INT NOT NULL,

    product_name_lenght INT NULL,
    product_description_lenght INT NULL,
    product_photos_qty INT NULL,

    product_weight_g INT NULL,
    product_length_cm INT NULL,
    product_height_cm INT NULL,
    product_width_cm INT NULL,

    CONSTRAINT FK_PRODUTO_CATEGORIA
        FOREIGN KEY (categoria_id)
        REFERENCES negocio.CATEGORIA_PRODUTO(categoria_id)
);
GO

CREATE TABLE negocio.CLIENTE
(
    customer_unique_id VARCHAR(50) PRIMARY KEY,

    customer_id VARCHAR(50) NOT NULL,

    customer_zip_code_prefix INT NULL,
    customer_city VARCHAR(100) NULL,
    customer_state CHAR(2) NULL
);
GO

CREATE TABLE negocio.PEDIDO
(
    order_id VARCHAR(50) PRIMARY KEY,

    customer_id VARCHAR(50) NOT NULL,

    order_status VARCHAR(30) NULL,

    order_purchase_timestamp DATETIME NULL,
    order_approved_at DATETIME NULL,
    order_delivered_carrier_date DATETIME NULL,
    order_delivered_customer_date DATETIME NULL,
    order_estimated_delivery_date DATETIME NULL
);
GO

CREATE TABLE negocio.VENDEDOR
(
    seller_id VARCHAR(50) PRIMARY KEY,

    seller_zip_code_prefix INT NULL,
    seller_city VARCHAR(100) NULL,
    seller_state CHAR(2) NULL
);
GO

CREATE TABLE negocio.ITEM_PEDIDO
(
    order_id VARCHAR(50) NOT NULL,
    order_item_id INT NOT NULL,

    product_id VARCHAR(50) NOT NULL,
    seller_id VARCHAR(50) NOT NULL,

    shipping_limit_date DATETIME NULL,

    price DECIMAL(10,2) NULL,
    freight_value DECIMAL(10,2) NULL,

    CONSTRAINT PK_ITEM_PEDIDO
        PRIMARY KEY (order_id, order_item_id),

    CONSTRAINT FK_ITEM_PEDIDO_PEDIDO
        FOREIGN KEY (order_id)
        REFERENCES negocio.PEDIDO(order_id),

    CONSTRAINT FK_ITEM_PEDIDO_PRODUTO
        FOREIGN KEY (product_id)
        REFERENCES negocio.PRODUTO(product_id),

    CONSTRAINT FK_ITEM_PEDIDO_VENDEDOR
        FOREIGN KEY (seller_id)
        REFERENCES negocio.VENDEDOR(seller_id)
);
GO

CREATE TABLE negocio.PAGAMENTO
(
    pagamento_id INT IDENTITY(1,1) PRIMARY KEY,

    order_id VARCHAR(50) NOT NULL,

    payment_sequential INT NULL,
    payment_type VARCHAR(30) NULL,
    payment_installments INT NULL,
    payment_value DECIMAL(10,2) NULL,

    CONSTRAINT FK_PAGAMENTO_PEDIDO
        FOREIGN KEY (order_id)
        REFERENCES negocio.PEDIDO(order_id)
);
GO

CREATE TABLE negocio.AVALIACAO
(
    review_id VARCHAR(50) PRIMARY KEY,

    order_id VARCHAR(50) NOT NULL,

    review_score INT NULL,
    review_comment_title VARCHAR(500) NULL,
    review_comment_message VARCHAR(MAX) NULL,

    review_creation_date DATETIME NULL,
    review_answer_timestamp DATETIME NULL,

    CONSTRAINT FK_AVALIACAO_PEDIDO
        FOREIGN KEY (order_id)
        REFERENCES negocio.PEDIDO(order_id)
);
GO

SELECT *
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_SCHEMA = 'negocio';

SELECT
    fk.name AS foreign_key,
    OBJECT_NAME(fk.parent_object_id) AS tabela_origem,
    COL_NAME(fkc.parent_object_id, fkc.parent_column_id) AS coluna_origem,
    OBJECT_NAME(fk.referenced_object_id) AS tabela_destino,
    COL_NAME(fkc.referenced_object_id, fkc.referenced_column_id) AS coluna_destino
FROM sys.foreign_keys fk
INNER JOIN sys.foreign_key_columns fkc
    ON fk.object_id = fkc.constraint_object_id
ORDER BY tabela_origem;

SELECT
    t.name AS tabela,
    c.name AS coluna,
    ty.name AS tipo,
    c.max_length,
    c.is_nullable
FROM sys.tables t
INNER JOIN sys.columns c
    ON t.object_id = c.object_id
INNER JOIN sys.types ty
    ON c.user_type_id = ty.user_type_id
WHERE SCHEMA_NAME(t.schema_id) = 'negocio'
ORDER BY t.name, c.column_id;

SELECT COUNT(*)
FROM negocio.CATEGORIA_PRODUTO;

SELECT TOP 10 *
FROM negocio.CATEGORIA_PRODUTO;

sp_help 'negocio.PRODUTO'

ALTER TABLE negocio.PRODUTO
ALTER COLUMN categoria_id INT NULL;

INSERT INTO negocio.CATEGORIA_PRODUTO
(
    product_category_name,
    product_category_name_english
)
VALUES
(
    'pc_gamer',
    'pc_gamer'
),
(
    'portateis_cozinha_e_preparadores_de_alimentos',
    'kitchen_portables_and_food_preparers'
);

SELECT COUNT(*)
FROM negocio.CATEGORIA_PRODUTO;

SELECT COUNT(*)
FROM negocio.PRODUTO;

SELECT COUNT(*)
FROM negocio.CLIENTE;

sp_help 'negocio.PEDIDO'

ALTER TABLE negocio.PEDIDO
ADD customer_unique_id VARCHAR(50);

SELECT COUNT(*)
FROM negocio.PEDIDO;

SELECT COUNT(*)
FROM negocio.ITEM_PEDIDO;

sp_help 'negocio.PAGAMENTO'

sp_help 'negocio.VENDEDOR'

SELECT COUNT(*)
FROM negocio.PAGAMENTO;


ALTER TABLE negocio.PAGAMENTO
ADD CONSTRAINT UQ_PAGAMENTO_ORDER_SEQ
UNIQUE (order_id, payment_sequential);

SELECT COUNT(*)
FROM negocio.ITEM_PEDIDO;

SELECT TOP 10 *
FROM negocio.ITEM_PEDIDO;

CREATE TABLE dw.DIM_PAGAMENTO (

    sk_pagamento INT IDENTITY(1,1) PRIMARY KEY,

    payment_type VARCHAR(30),

    payment_installments INT

)

INSERT INTO dw.DIM_PAGAMENTO
(
    payment_type,
    payment_installments
)

SELECT DISTINCT

    payment_type,
    payment_installments

FROM negocio.PAGAMENTO

SELECT *
FROM dw.DIM_PAGAMENTO
ORDER BY payment_type, payment_installments

ALTER TABLE dw.FATO_VENDAS
ADD sk_pagamento INT;

SELECT TOP 5 *
FROM dw.FATO_VENDAS

SELECT TOP 10
    payment_type,
    payment_installments,
    sk_pagamento
FROM dw.DIM_PAGAMENTO
ORDER BY sk_pagamento

SELECT TOP 10
    fv.order_id,
    p.payment_type,
    p.payment_installments,
    dp.sk_pagamento
FROM dw.FATO_VENDAS fv

INNER JOIN negocio.PAGAMENTO p
    ON fv.order_id = p.order_id

INNER JOIN dw.DIM_PAGAMENTO dp
    ON p.payment_type = dp.payment_type
   AND p.payment_installments = dp.payment_installments

WHERE p.payment_sequential = 1;

UPDATE fv
SET fv.sk_pagamento = dp.sk_pagamento

FROM dw.FATO_VENDAS fv

INNER JOIN negocio.PAGAMENTO p
    ON fv.order_id = p.order_id

INNER JOIN dw.DIM_PAGAMENTO dp
    ON p.payment_type = dp.payment_type
   AND p.payment_installments = dp.payment_installments

WHERE p.payment_sequential = 1;

SELECT TOP 10
    order_id,
    sk_pagamento
FROM dw.FATO_VENDAS
WHERE sk_pagamento IS NOT NULL

ALTER TABLE dw.FATO_VENDAS
ADD review_score INT;

UPDATE fv
SET fv.review_score = a.review_score
FROM dw.FATO_VENDAS fv
JOIN negocio.AVALIACAO a
on fv.order_id = a.order_id 

select a.review_score
FROM dw.FATO_VENDAS fv
JOIN negocio.AVALIACAO a
on fv.order_id = a.order_id 


select top 10 * from dw.FATO_VENDAS