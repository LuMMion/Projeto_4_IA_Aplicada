import pyodbc


def obter_faturamento_mes(ano, mes):

    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=Projeto4_IA_Aplicada;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    cursor = conn.cursor()

    query = f"""
    SELECT
        SUM(f.valor_produto)
    FROM dw.FATO_VENDAS f
    JOIN dw.DIM_TEMPO t
        ON f.sk_tempo = t.sk_tempo
    WHERE t.ano = {ano}
      AND t.mes = {mes}
    """

    cursor.execute(query)

    resultado = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return resultado

def obter_periodo_disponivel():

    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=Projeto4_IA_Aplicada;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    cursor = conn.cursor()

    query = """
    SELECT
        MIN(ano),
        MAX(ano)
    FROM dw.DIM_TEMPO
    """

    cursor.execute(query)

    resultado = cursor.fetchone()

    cursor.close()
    conn.close()
    
    return resultado[0], resultado[1]

def obter_quantidade_pedidos_mes(ano, mes):
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=Projeto4_IA_Aplicada;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    cursor = conn.cursor()

    query = f"""
    SELECT COUNT(DISTINCT f.order_id)
    FROM dw.FATO_VENDAS f
    JOIN dw.DIM_TEMPO t
        ON f.sk_tempo = t.sk_tempo
    WHERE t.ano = {ano}
      AND t.mes = {mes}
    """

    cursor.execute(query)

    resultado = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return resultado

def obter_ticket_medio_mes(ano, mes):

    faturamento = obter_faturamento_mes(ano, mes)

    quantidade_pedidos = obter_quantidade_pedidos_mes(ano, mes)

    if faturamento is None or quantidade_pedidos == 0:
        return None

    ticket_medio = faturamento / quantidade_pedidos

    return round(ticket_medio, 2)

def obter_comparacao_faturamento(
    ano1,
    mes1,
    ano2,
    mes2
):
    faturamento1 = obter_faturamento_mes(
        ano1,
        mes1
    )

    faturamento2 = obter_faturamento_mes(
        ano2,
        mes2
    )

    if faturamento1 is None or faturamento2 is None:
        return None
    
    variacao_percentual = (
    (faturamento2 - faturamento1)
    / faturamento1
    ) * 100

    tendencia = obter_tendencia(variacao_percentual)

    return {
    "mes1": mes1,
    "ano1": ano1,
    "mes2": mes2,
    "ano2": ano2,    
    "faturamento1": faturamento1,
    "faturamento2": faturamento2,
    "variacao_percentual": round(variacao_percentual, 2),
    "tendencia": tendencia
    }

def obter_top_categorias_mes(
                            ano,
                            mes,
                            limite=5):

     conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=Projeto4_IA_Aplicada;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

     cursor = conn.cursor()

     query = f"""
        SELECT TOP ({limite})

            dp.product_category_name,

            SUM(fv.valor_total_item) AS faturamento

        FROM dw.FATO_VENDAS fv

        INNER JOIN dw.DIM_PRODUTO dp
            ON fv.sk_produto = dp.sk_produto

        INNER JOIN dw.DIM_TEMPO dt
            ON fv.sk_tempo = dt.sk_tempo

        WHERE dt.ano = ?
        AND dt.mes = ?

        GROUP BY
            dp.product_category_name

        ORDER BY
            faturamento DESC
        """
     cursor.execute(
            query,
            ano,
            mes
        )

     resultado = cursor.fetchall()

     categorias = []

     for linha in resultado:

            categorias.append(
                {
                    "categoria": linha[0],
                    "faturamento": float(linha[1])
                }
            )

     cursor.close()
     conn.close()

     return categorias

def obter_top_estados_mes(
    ano,
    mes,
    limite=5
):
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=Projeto4_IA_Aplicada;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    cursor = conn.cursor()
    
    query = f"""
        SELECT TOP ({limite})

            dc.customer_state,
            SUM(fv.valor_total_item) AS faturamento

        FROM dw.FATO_VENDAS fv

        INNER JOIN dw.DIM_CLIENTE dc
        ON fv.sk_cliente = dc.sk_cliente

        INNER JOIN dw.DIM_TEMPO dt
        ON fv.sk_tempo = dt.sk_tempo

        WHERE dt.ano = ?
        AND dt.mes = ?

        GROUP BY dc.customer_state

        ORDER BY faturamento DESC
        """
    cursor.execute(
                query,
                ano,
                mes
            )

    resultado = cursor.fetchall()

    estados = []

    for linha in resultado:

            estados.append(
                {
                    "estado": linha[0],
                    "faturamento": float(linha[1])
                }
            )

    cursor.close()
    conn.close()

    return estados

def obter_top_cidades_vendedores_mes(
    ano,
    mes,
    limite=5
):
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=Projeto4_IA_Aplicada;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    cursor = conn.cursor()

    query = f"""
    SELECT TOP ({limite})

        dv.seller_city,

        SUM(fv.valor_total_item) AS faturamento

    FROM dw.FATO_VENDAS fv

    INNER JOIN dw.DIM_VENDEDOR dv
        ON fv.sk_vendedor = dv.sk_vendedor

    INNER JOIN dw.DIM_TEMPO dt
        ON fv.sk_tempo = dt.sk_tempo

    WHERE
        dt.ano = ?
        AND dt.mes = ?

    GROUP BY
        dv.seller_city

    ORDER BY
        faturamento DESC
    """

    cursor.execute(
    query,
    ano,
    mes
    )

    resultado = cursor.fetchall()

    cursor.close()
    conn.close()

    cidades_vendedores = []

    for linha in resultado:

        cidades_vendedores.append(
            {
                "cidade_vendedor": linha[0],
                "faturamento": float(linha[1])
            }
        )

    return cidades_vendedores

def obter_top_pagamentos_mes(
    ano,
    mes,
    limite=5):

    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=Projeto4_IA_Aplicada;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    cursor = conn.cursor()

    query = f"""
    SELECT TOP ({limite})

        dp.payment_type,
        SUM(fv.valor_total_item) AS faturamento

    FROM dw.FATO_VENDAS fv

    INNER JOIN dw.DIM_PAGAMENTO dp
        ON fv.sk_pagamento = dp.sk_pagamento


    INNER JOIN dw.DIM_TEMPO dt
        ON fv.sk_tempo = dt.sk_tempo

    WHERE
        dt.ano = ?
        AND dt.mes = ?

    GROUP BY dp.payment_type
            
    ORDER BY faturamento DESC
    """

    cursor.execute(
    query,
    ano,
    mes
    )

    resultado = cursor.fetchall()

    cursor.close()
    conn.close() 

    return resultado

def obter_nota_media_mes(ano,mes):

    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=Projeto4_IA_Aplicada;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    cursor = conn.cursor()

    query = f"""
        SELECT
            AVG(CAST(fv.review_score AS FLOAT)) AS score
        FROM dw.FATO_VENDAS fv
        INNER JOIN dw.DIM_TEMPO dt
            ON fv.sk_tempo = dt.sk_tempo
        WHERE
            dt.ano = ?
            AND dt.mes = ?
    """

    cursor.execute(
    query,
    ano,
    mes
    )

    resultado = cursor.fetchone()[0]

    cursor.close()
    conn.close() 

    return round(resultado, 2)

def obter_resumo_executivo_mes(
    ano,
    mes):
     
    faturamento = obter_faturamento_mes(
        ano,
        mes
    )

    pedidos = obter_quantidade_pedidos_mes(
        ano,
        mes
    )

    ticket = obter_ticket_medio_mes(
        ano,
        mes
    )

    categorias = obter_top_categorias_mes(
        ano,
        mes
    )

    estados = obter_top_estados_mes(
        ano,
        mes
    )

    pagamentos = obter_top_pagamentos_mes(
        ano,
        mes
    )

    nota = obter_nota_media_mes(
        ano,
        mes
    )

    resumo = {
    "faturamento": faturamento,
    "pedidos": pedidos,
    "ticket_medio": ticket,
    "categoria_lider": categorias[0],
    "estado_lider": estados[0],
    "pagamento_lider": pagamentos[0],
    "nota_media": nota
    }

    return resumo

def obter_comparacao_pedidos(
    ano1,
    mes1,
    ano2,
    mes2
):

    pedidos1 = obter_quantidade_pedidos_mes(ano1, mes1)
    pedidos2 = obter_quantidade_pedidos_mes(ano2, mes2)

    variacao_absoluta = pedidos2 - pedidos1

    if pedidos1 > 0:
        variacao_percentual = (
            variacao_absoluta / pedidos1
        ) * 100
    else:
        variacao_percentual = 0

    tendencia = obter_tendencia(variacao_percentual)

    return {
        "periodo_1": f"{mes1:02d}/{ano1}",
        "pedidos_1": pedidos1,
        "periodo_2": f"{mes2:02d}/{ano2}",
        "pedidos_2": pedidos2,
        "variacao_absoluta": variacao_absoluta,
        "variacao_percentual": round(variacao_percentual, 2),
        "tendencia": tendencia
    }

def obter_comparacao_ticket_medio(
    ano1,
    mes1,
    ano2,
    mes2
):
    ticket1 = obter_ticket_medio_mes(
    ano1,
    mes1
    )

    ticket2 = obter_ticket_medio_mes(
        ano2,
        mes2
    )

    variacao_absoluta = ticket2 - ticket1

    if ticket1 is not None and ticket1 > 0:
        variacao_percentual = (
            variacao_absoluta / ticket1
        ) * 100
    else:
        variacao_percentual = 0

    tendencia = obter_tendencia(variacao_percentual)

    return {
        "periodo_1": f"{mes1:02d}/{ano1}",
        "ticket_1": ticket1,
        "periodo_2": f"{mes2:02d}/{ano2}",
        "ticket_2": ticket2,
        "variacao_absoluta": variacao_absoluta,
        "variacao_percentual": round(
            variacao_percentual,
            2
        ),
        "tendencia": tendencia
    }

def obter_comparacao_nota_media(
    ano1,
    mes1,
    ano2,
    mes2
):
    nota1 = obter_nota_media_mes(
    ano1,
    mes1
    )

    nota2 = obter_nota_media_mes(
    ano2,
    mes2
    )

    variacao_absoluta = nota2 - nota1

    if nota1 is not None and nota1 > 0:
        variacao_percentual = (
            variacao_absoluta / nota1
        ) * 100
    else:
        variacao_percentual = 0

    tendencia = obter_tendencia(variacao_percentual)

    return {
        "periodo_1": f"{mes1:02d}/{ano1}",
        "nota_1": nota1,
        "periodo_2": f"{mes2:02d}/{ano2}",
        "nota_2": nota2,
        "variacao_absoluta": round(variacao_absoluta,2),
        "variacao_percentual": round(
            variacao_percentual,
            2
        ),
        "tendencia": tendencia
    }

def obter_analise_financeira(
    ano,
    mes
):

    faturamento = obter_faturamento_mes(
        ano,
        mes
    )

    pedidos = obter_quantidade_pedidos_mes(
        ano,
        mes
    )

    ticket = obter_ticket_medio_mes(
        ano,
        mes
    )

    return {
        "analise":"financeira",
        "periodo": f"{mes:02d}/{ano}",
        "status": "sucesso",
        "indicadores": {
            "faturamento": faturamento,
            "pedidos": pedidos,
            "ticket_medio": ticket
        }
    }

def obter_analise_comercial(
    ano,
    mes
):

    categorias = obter_top_categorias_mes(
        ano,
        mes
    )

    estados = obter_top_estados_mes(
        ano,
        mes
    )

    vendedores = obter_top_cidades_vendedores_mes(
        ano,
        mes
    )

    return {
        "analise": "comercial",
        "periodo": f"{mes:02d}/{ano}",
        "status": "sucesso",
        "indicadores": {
            "top_categorias": categorias,
            "top_estados": estados,
            "top_vendedores": vendedores
        }
    }

def obter_analise_satisfacao(
    ano,
    mes
):

    nota_media = obter_nota_media_mes(
        ano,
        mes
    )

    return {

        "analise": "satisfacao",

        "periodo": f"{mes:02d}/{ano}",

        "status": "sucesso",

        "indicadores": {

            "nota_media": nota_media

        }

    }

def obter_tendencia(variacao):

    if variacao > 0:
        return "crescimento"

    elif variacao < 0:
        return "redução"

    return "estabilidade"