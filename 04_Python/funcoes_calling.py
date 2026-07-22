from funcoes_sql import (obter_faturamento_mes,obter_quantidade_pedidos_mes,
                         obter_ticket_medio_mes, obter_comparacao_faturamento,
                         obter_top_categorias_mes, obter_top_estados_mes,
                         obter_top_cidades_vendedores_mes,
                         obter_top_pagamentos_mes,obter_nota_media_mes,
                         obter_resumo_executivo_mes,obter_comparacao_pedidos,
                         obter_comparacao_ticket_medio,obter_comparacao_nota_media,
                         obter_analise_financeira,obter_analise_comercial,
                         obter_analise_satisfacao)

def executar_tool(item, argumentos, historico_contexto):
     
    resultado = {}

    # ----------------------------
    # FATURAMENTO
    # ----------------------------

    if item.name == "obter_faturamento_mes":

        faturamento = obter_faturamento_mes(
            argumentos["ano"],
            argumentos["mes"]
        )

        historico_contexto.append(
            {
                "tipo_consulta": "faturamento",
                "ano": argumentos["ano"],
                "mes": argumentos["mes"]
            }
        )

        resultado["faturamento"] = faturamento

        return resultado
    # ----------------------------
    # PEDIDOS
    # ----------------------------
    elif item.name == "obter_quantidade_pedidos_mes":
        
        quantidade_pedidos = obter_quantidade_pedidos_mes(
            argumentos["ano"],
            argumentos["mes"]
        )

        historico_contexto.append(
            {
                "tipo_consulta": "pedidos",
                "ano": argumentos["ano"],
                "mes": argumentos["mes"]
            }
        )

        resultado["quantidade_pedidos"] = quantidade_pedidos

        return resultado
    
    # ----------------------------
    # TICKET MÉDIO
    # ----------------------------

    elif item.name == "obter_ticket_medio_mes":

        ticket_medio = obter_ticket_medio_mes(
            argumentos["ano"],
            argumentos["mes"]
        )

        historico_contexto.append(
            {
                "tipo_consulta": "ticket_medio",
                "ano": argumentos["ano"],
                "mes": argumentos["mes"]
            }
        )

        resultado["ticket_medio"] = ticket_medio

        return resultado

    # ----------------------------
    # COMPARAÇÃO FATURAMENTO
    # ----------------------------

    elif item.name == "obter_comparacao_faturamento":

        comparacao = obter_comparacao_faturamento(
            argumentos["ano1"],
            argumentos["mes1"],
            argumentos["ano2"],
            argumentos["mes2"]
        )

        historico_contexto.append(
            {
                "tipo_consulta": "comparacao_faturamento",
                "ano1": argumentos["ano1"],
                "mes1": argumentos["mes1"],
                "ano2": argumentos["ano2"],
                "mes2": argumentos["mes2"]
            }
        )

        resultado["comparacao"] = comparacao

        return resultado

    # -------------------------
    # TOP 5 CATEGORIAS
    # -------------------------    

    elif item.name == "obter_top_categorias_mes":

        top_categorias = obter_top_categorias_mes(
            argumentos["ano"],
            argumentos["mes"]
        )

        historico_contexto.append(
            {
                "tipo_consulta": "categorias",
                "ano": argumentos["ano"],
                "mes": argumentos["mes"]
            }
        )

        resultado["top_categorias"] = top_categorias

        return resultado

    # -------------------------
    # TOP 5 ESTADOS
    # -------------------------

    elif item.name == "obter_top_estados_mes":

        top_estados = obter_top_estados_mes(
            argumentos["ano"],
            argumentos["mes"]
        )

        historico_contexto.append(
            {
                "tipo_consulta": "estados",
                "ano": argumentos["ano"],
                "mes": argumentos["mes"]
            }
        )

        resultado["top_estados"] = top_estados

        return resultado
    # -------------------------
    # TOP 5 VENDEDORES
    # -------------------------

    elif item.name == "obter_top_cidades_vendedores_mes":

        top_cidades_vendedores = obter_top_cidades_vendedores_mes(
            argumentos["ano"],
            argumentos["mes"]
        )

        historico_contexto.append(
            {
                "tipo_consulta": "vendedores",
                "ano": argumentos["ano"],
                "mes": argumentos["mes"]
            }
        )

        resultado["top_cidades_vendedores"] = top_cidades_vendedores

        return resultado
    
    # -------------------------
    # TOP 5 PAGAMENTOS
    # -------------------------

    elif item.name == "obter_top_pagamentos_mes":

        top_pagamentos = obter_top_pagamentos_mes(
            argumentos["ano"],
            argumentos["mes"]
        )

        historico_contexto.append(
            {
                "tipo_consulta": "pagamentos",
                "ano": argumentos["ano"],
                "mes": argumentos["mes"]
            }
        )

        resultado["top_pagamentos"] = top_pagamentos

        return resultado

    # -------------------------
    # AVALIAÇÃO MÉDIA
    # -------------------------

    elif item.name == "obter_nota_media_mes":

        nota_media = obter_nota_media_mes(
            argumentos["ano"],
            argumentos["mes"]
        )

        historico_contexto.append(
            {
                "tipo_consulta": "nota_media",
                "ano": argumentos["ano"],
                "mes": argumentos["mes"]
            }
        )

        resultado["nota_media"] = nota_media

        return resultado 
    
    # -------------------------
    # RESUMO EXECUTIVO
    # -------------------------

    elif item.name == "obter_resumo_executivo_mes":

        resumo = obter_resumo_executivo_mes(
            argumentos["ano"],
            argumentos["mes"]
        )

        historico_contexto.append(
            {
                "tipo_consulta": "resumo_executivo",
                "ano": argumentos["ano"],
                "mes": argumentos["mes"]
            }
        )

        resultado["resumo"] = resumo

        return resultado 

    # ----------------------------
    # COMPARAÇÃO PEDIDO
    # ----------------------------

    elif item.name == "obter_comparacao_pedidos":

        comparacao_pedido = obter_comparacao_pedidos(
            argumentos["ano1"],
            argumentos["mes1"],
            argumentos["ano2"],
            argumentos["mes2"]
        )

        historico_contexto.append(
        {
            "tipo_consulta": "comparacao_pedidos",
            "ano1": argumentos["ano1"],
            "mes1": argumentos["mes1"],
            "ano2": argumentos["ano2"],
            "mes2": argumentos["mes2"]
        }
        )

        resultado["comparacao_pedido"] = comparacao_pedido

        return resultado 

    # ----------------------------
    # COMPARAÇÃO TICKET MEDIO
    # ----------------------------

    elif item.name == "obter_comparacao_ticket_medio":

        comparacao_ticket = obter_comparacao_ticket_medio(
            argumentos["ano1"],
            argumentos["mes1"],
            argumentos["ano2"],
            argumentos["mes2"]
        )

        
        historico_contexto.append(
        {
            "tipo_consulta": "comparacao_ticket",
            "ano1": argumentos["ano1"],
            "mes1": argumentos["mes1"],
            "ano2": argumentos["ano2"],
            "mes2": argumentos["mes2"]
        }
        )

        resultado["comparacao_ticket"] = comparacao_ticket

        return resultado 

    # ----------------------------
    # COMPARAÇÃO NOTA MÉDIA
    # ----------------------------

    elif item.name == "obter_comparacao_nota_media":

        comparacao_nota = obter_comparacao_nota_media(
            argumentos["ano1"],
            argumentos["mes1"],
            argumentos["ano2"],
            argumentos["mes2"]
        )

        
        historico_contexto.append(
        {
            "tipo_consulta": "comparacao_nota",
            "ano1": argumentos["ano1"],
            "mes1": argumentos["mes1"],
            "ano2": argumentos["ano2"],
            "mes2": argumentos["mes2"]
        }
        )

        resultado["comparacao_nota"] = comparacao_nota

        return resultado 

    # ----------------------------
    # ANALISE FINANCEIRA
    # ----------------------------

    elif item.name == "obter_analise_financeira":

        analise_financeira = obter_analise_financeira(
            argumentos["ano"],
            argumentos["mes"]
        )

        if analise_financeira is not None:
            historico_contexto.append(
                {
                    "tipo_consulta": "analise_financeira",
                    "ano": argumentos["ano"],
                    "mes": argumentos["mes"]
                }
            )

            resultado["analise_financeira"] = analise_financeira

            return resultado 

    # ----------------------------
    # ANALISE COMERCIAL
    # ----------------------------

    elif item.name == "obter_analise_comercial":

        analise_comercial = obter_analise_comercial(
            argumentos["ano"],
            argumentos["mes"]
        )

        if analise_comercial is not None:
            historico_contexto.append(
                {
                    "tipo_consulta": "analise_comercial",
                    "ano": argumentos["ano"],
                    "mes": argumentos["mes"]
                }
            )

            resultado["analise_comercial"] = analise_comercial

            return resultado 
 

    # -------------------------
    # SATISFAÇÃO DO CLIENTE
    # -------------------------

    elif item.name == "obter_analise_satisfacao":

        analise_satisfacao = obter_analise_satisfacao(
            argumentos["ano"],
            argumentos["mes"]
        )
        if analise_satisfacao is not None:
            historico_contexto.append(
                {
                    "tipo_consulta": "analise_satisfacao",
                    "ano": argumentos["ano"],
                    "mes": argumentos["mes"]
                }
            )

            resultado["analise_satisfacao"] = analise_satisfacao

            return resultado 
        
    return {}
    
 

