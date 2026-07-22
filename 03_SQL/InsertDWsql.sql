CREATE SCHEMA dw;

CREATE TABLE dw.DIM_CLIENTE
(
    sk_cliente INT IDENTITY(1,1) PRIMARY KEY,

    customer_unique_id VARCHAR(50),
    customer_id VARCHAR(50),

    customer_zip_code_prefix INT,

    customer_city VARCHAR(100),
    customer_state VARCHAR(10)
);

SELECT *
FROM dw.DIM_CLIENTE;

CREATE TABLE dw.DIM_PRODUTO
(
    sk_produto INT IDENTITY(1,1) PRIMARY KEY,

    product_id VARCHAR(50),

    product_category_name VARCHAR(100),
    product_category_name_english VARCHAR(100),

    product_name_lenght INT,
    product_description_lenght INT,

    product_photos_qty INT,

    product_weight_g INT,

    product_length_cm DECIMAL(10,2),
    product_height_cm DECIMAL(10,2),
    product_width_cm DECIMAL(10,2),

    volume_produto DECIMAL(18,2)
);

SELECT *
FROM dw.DIM_PRODUTO;

CREATE TABLE dw.DIM_VENDEDOR
(
    sk_vendedor INT IDENTITY(1,1) PRIMARY KEY,

    seller_id VARCHAR(50),

    seller_zip_code_prefix INT,

    seller_city VARCHAR(100),
    seller_state VARCHAR(10)
);

SELECT *
FROM dw.DIM_VENDEDOR;

CREATE TABLE dw.DIM_TEMPO
(
    sk_tempo INT IDENTITY(1,1) PRIMARY KEY,

    data_completa DATE,

    dia INT,
    mes INT,
    ano INT,

    trimestre INT,

    nome_mes VARCHAR(20),

    dia_semana VARCHAR(20),

    fim_de_semana VARCHAR(3)
);

SELECT *
FROM dw.DIM_TEMPO;

CREATE TABLE dw.FATO_VENDAS
(
    sk_cliente INT NOT NULL,
    sk_produto INT NOT NULL,
    sk_vendedor INT NOT NULL,
    sk_tempo INT NOT NULL,

    valor_produto DECIMAL(10,2),
    valor_frete DECIMAL(10,2),
    valor_total_item DECIMAL(10,2),

    quantidade_vendida INT
);

SELECT *
FROM dw.FATO_VENDAS;

INSERT INTO dw.DIM_CLIENTE (customer_unique_id,customer_id,customer_zip_code_prefix,customer_city,customer_state)
SELECT customer_unique_id ,
    customer_id ,
    customer_zip_code_prefix ,
    customer_city ,
    customer_state
FROM negocio.CLIENTE;

SELECT *
FROM dw.DIM_CLIENTE;

INSERT INTO dw.DIM_VENDEDOR
(
    seller_id,
    seller_zip_code_prefix,
    seller_city,
    seller_state
)
SELECT
    seller_id,
    seller_zip_code_prefix,
    seller_city,
    seller_state
FROM negocio.VENDEDOR;

SELECT COUNT(*)
FROM negocio.VENDEDOR;

SELECT COUNT(*)
FROM dw.DIM_VENDEDOR;


INSERT INTO dw.DIM_PRODUTO
(
    product_id,
    product_category_name,
    product_category_name_english,

    product_name_lenght,
    product_description_lenght,

    product_photos_qty,

    product_weight_g,

    product_length_cm,
    product_height_cm,
    product_width_cm,

    volume_produto
)

SELECT
    p.product_id,

    c.product_category_name,
    c.product_category_name_english,

    p.product_name_lenght,
    p.product_description_lenght,

    p.product_photos_qty,

    p.product_weight_g,

    p.product_length_cm,
    p.product_height_cm,
    p.product_width_cm,

    (
        p.product_length_cm
        * p.product_height_cm
        * p.product_width_cm
    ) AS volume_produto

FROM negocio.PRODUTO p
INNER JOIN negocio.CATEGORIA_PRODUTO c
    ON p.categoria_id = c.categoria_id;


SELECT COUNT(*)
FROM negocio.PRODUTO;

SELECT COUNT(*)
FROM dw.DIM_PRODUTO;

SELECT COUNT(*)
FROM negocio.PRODUTO
WHERE categoria_id IS NULL;

SELECT COUNT(*)
FROM negocio.PRODUTO p
LEFT JOIN negocio.CATEGORIA_PRODUTO c
    ON p.categoria_id = c.categoria_id
WHERE c.categoria_id IS NULL;

SELECT COUNT(DISTINCT CAST(order_purchase_timestamp AS DATE))
FROM negocio.PEDIDO;

SELECT
    MIN(CAST(order_purchase_timestamp AS DATE)) AS data_minima,
    MAX(CAST(order_purchase_timestamp AS DATE)) AS data_maxima
FROM negocio.PEDIDO;


INSERT INTO dw.DIM_TEMPO
(
    data_completa,
    dia,
    mes,
    ano,
    trimestre,
    nome_mes,
    dia_semana,
    fim_de_semana
)

SELECT DISTINCT

    CAST(order_purchase_timestamp AS DATE) AS data_completa,

    DAY(order_purchase_timestamp) AS dia,

    MONTH(order_purchase_timestamp) AS mes,

    YEAR(order_purchase_timestamp) AS ano,

    DATEPART(QUARTER, order_purchase_timestamp) AS trimestre,

    DATENAME(MONTH, order_purchase_timestamp) AS nome_mes,

    DATENAME(WEEKDAY, order_purchase_timestamp) AS dia_semana,

    CASE
        WHEN DATENAME(WEEKDAY, order_purchase_timestamp)
             IN ('Saturday','Sunday')
        THEN 'Sim'
        ELSE 'Não'
    END AS fim_de_semana

FROM negocio.PEDIDO

WHERE order_purchase_timestamp IS NOT NULL;

SELECT COUNT(*)
FROM dw.DIM_TEMPO;

SELECT top 10 *
FROM dw.DIM_TEMPO;

UPDATE dw.DIM_TEMPO SET fim_de_semana = 'Sim'
where dia_semana in ('Sábado','Domingo')

SELECT TOP 20
       data_completa,
       dia_semana,
       fim_de_semana
FROM dw.DIM_TEMPO
WHERE dia_semana IN ('Sábado','Domingo');


SELECT 

    dc.sk_cliente,

    dp.sk_produto,

    dv.sk_vendedor,

    dt.sk_tempo,

    ip.price AS valor_produto,

    ip.freight_value AS valor_frete,

    ip.price + ip.freight_value AS valor_total_item,

    1 AS quantidade_vendida

FROM negocio.ITEM_PEDIDO ip

INNER JOIN negocio.PEDIDO p
    ON ip.order_id = p.order_id

INNER JOIN dw.DIM_CLIENTE dc
    ON p.customer_id = dc.customer_id

INNER JOIN dw.DIM_PRODUTO dp
    ON dp.product_id = ip.product_id

INNER JOIN dw.DIM_VENDEDOR dv
    ON dv.seller_id = ip.seller_id

INNER JOIN dw.DIM_TEMPO dt
    ON dt.data_completa = CAST(p.order_purchase_timestamp AS DATE);

SELECT COUNT(DISTINCT product_id)
FROM negocio.ITEM_PEDIDO;

SELECT COUNT(DISTINCT product_id)
FROM dw.DIM_PRODUTO;

ALTER TABLE dw.FATO_VENDAS
ADD order_id VARCHAR(50);

sp_help 'negocio.PEDIDO'

TRUNCATE TABLE dw.FATO_VENDAS;

INSERT INTO dw.FATO_VENDAS
(
    sk_cliente,
    sk_produto,
    sk_vendedor,
    sk_tempo,

    valor_produto,
    valor_frete,
    valor_total_item,

    quantidade_vendida,
    order_id
)

SELECT

    dc.sk_cliente,

    dp.sk_produto,

    dv.sk_vendedor,

    dt.sk_tempo,

    ip.price AS valor_produto,

    ip.freight_value AS valor_frete,

    ip.price + ip.freight_value AS valor_total_item,

    1 AS quantidade_vendida,

    p.order_id

FROM negocio.ITEM_PEDIDO ip

INNER JOIN negocio.PEDIDO p
    ON ip.order_id = p.order_id

INNER JOIN dw.DIM_CLIENTE dc
    ON p.customer_id = dc.customer_id

INNER JOIN dw.DIM_PRODUTO dp
    ON dp.product_id = ip.product_id

INNER JOIN dw.DIM_VENDEDOR dv
    ON dv.seller_id = ip.seller_id

INNER JOIN dw.DIM_TEMPO dt
    ON dt.data_completa = CAST(p.order_purchase_timestamp AS DATE);

SELECT COUNT(*)
FROM dw.FATO_VENDAS;

select top 10 * from dw.FATO_VENDAS;

SELECT SUM(valor_total_item)
FROM dw.FATO_VENDAS;

SELECT
    '1a. analise' as status,SUM(valor_total_item) AS faturamento_total
FROM dw.FATO_VENDAS;

SELECT
    '2a. analise' as status,
    dt.ano,

    SUM(fv.valor_total_item) AS faturamento

FROM dw.FATO_VENDAS fv

INNER JOIN dw.DIM_TEMPO dt
    ON fv.sk_tempo = dt.sk_tempo

GROUP BY dt.ano

ORDER BY dt.ano;

SELECT
    '3a. analise' as status,
    dt.ano,
    dt.mes,

    SUM(fv.valor_total_item) AS faturamento

FROM dw.FATO_VENDAS fv

INNER JOIN dw.DIM_TEMPO dt
    ON fv.sk_tempo = dt.sk_tempo

GROUP BY

    dt.ano,
    dt.mes

ORDER BY

    dt.ano,
    dt.mes;

SELECT TOP 10
    '4a. analise' as status,
    dp.product_category_name,

    SUM(fv.valor_total_item) AS faturamento

FROM dw.FATO_VENDAS fv

INNER JOIN dw.DIM_PRODUTO dp
    ON fv.sk_produto = dp.sk_produto

GROUP BY

    dp.product_category_name

ORDER BY

    faturamento DESC;


SELECT TOP 10
    '5a. analise' as status,
    dv.seller_state,

    SUM(fv.valor_total_item) AS faturamento

FROM dw.FATO_VENDAS fv

INNER JOIN dw.DIM_VENDEDOR dv
    ON fv.sk_vendedor = dv.sk_vendedor

GROUP BY

    dv.seller_state

ORDER BY

    faturamento DESC;


SELECT
    'Analise 1' as analise,
    dt.ano,
    dt.mes,

    SUM(fv.valor_total_item) AS faturamento,

    SUM(fv.quantidade_vendida) AS itens_vendidos

FROM dw.FATO_VENDAS fv

INNER JOIN dw.DIM_TEMPO dt
    ON fv.sk_tempo = dt.sk_tempo

GROUP BY

    dt.ano,
    dt.mes

ORDER BY

    dt.ano,
    dt.mes;

SELECT
    'Analise 2' as analise,
    AVG(valor_total_item) AS ticket_medio

FROM dw.FATO_VENDAS;

SELECT TOP 10
    'Analise 3' as analise,
    dc.customer_city,

    SUM(fv.valor_total_item) AS faturamento

FROM dw.FATO_VENDAS fv

INNER JOIN dw.DIM_CLIENTE dc
    ON fv.sk_cliente = dc.sk_cliente

GROUP BY

    dc.customer_city

ORDER BY

    faturamento DESC;

SELECT TOP 10
    'Analise 4' as analise,
    dp.product_category_name,

    SUM(fv.quantidade_vendida) AS quantidade_itens

FROM dw.FATO_VENDAS fv

INNER JOIN dw.DIM_PRODUTO dp
    ON fv.sk_produto = dp.sk_produto

GROUP BY

    dp.product_category_name

ORDER BY

    quantidade_itens DESC;

SELECT
    'Analise 5' as analise,
    dt.fim_de_semana,

    SUM(fv.valor_total_item) AS faturamento

FROM dw.FATO_VENDAS fv

INNER JOIN dw.DIM_TEMPO dt
    ON fv.sk_tempo = dt.sk_tempo

GROUP BY

    dt.fim_de_semana;