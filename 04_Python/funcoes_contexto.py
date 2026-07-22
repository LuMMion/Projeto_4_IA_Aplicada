from funcoes_formatacao import (
    formatar_forma_pagamento,
    formatar_estado,
    formatar_categoria,
    formatar_cidade,
    formatar_moeda,
    formatar_decimal,
    formatar_inteiro
)

def montar_contexto(dados):
    
    contexto = f"""
        PERGUNTA DO USUÁRIO:

        {dados["pergunta"]}
        """
    if dados["faturamento"] is not None:
        contexto += f"""
        Faturamento:
        R$ {formatar_moeda(dados["faturamento"])}

        """
    if dados["quantidade_pedidos"] is not None:
        contexto += f"""
        Quantidade de Pedidos:
        {formatar_inteiro(dados["quantidade_pedidos"])}

        """
    if dados["ticket_medio"] is not None:
        contexto += f"""
        Ticket Médio:
        R$ {formatar_moeda(dados["ticket_medio"])}

        """
    if dados["comparacao"] is not None:
        contexto += f"""
        Comparação de Faturamento:
 
        Período 1:
        {dados["comparacao"]['mes1']}/{dados["comparacao"]['ano1']}
        Faturamento: R$ {formatar_moeda(dados["comparacao"]["faturamento1"])}

        Período 2:
        {dados["comparacao"]['mes2']}/{dados["comparacao"]['ano2']}
        Faturamento: R$ {formatar_moeda(dados["comparacao"]["faturamento2"])}

        Variação Percentual:
        {formatar_decimal(dados["comparacao"]["variacao_percentual"])}%

        Tendência:
        {dados["comparacao"]['tendencia']}

        """

    if dados["top_categorias"] is not None:

        contexto += """
        Categorias:
        """

        for categoria in dados["top_categorias"]:

            nome_categoria = formatar_categoria(categoria["categoria"])

            contexto += f"""
            - {nome_categoria}: R$ {formatar_moeda(categoria["faturamento"])}

            """
    
    if dados["top_estados"] is not None:

        contexto += """
        Estados:
        """

        for estado in dados["top_estados"]:

            nome_estado = formatar_estado(estado["estado"])

            contexto += f"""
            - {nome_estado}: R$ {formatar_moeda(estado["faturamento"])}

            """


    if dados["top_cidades_vendedores"] is not None:

        contexto += """
        Cidades:
        """

        for cidade in dados["top_cidades_vendedores"]:

            nome_cidade = formatar_cidade(cidade["cidade_vendedor"])

            contexto += f"""
            - {nome_cidade}: R$ {formatar_moeda(cidade["faturamento"])}

            """


    if dados["top_pagamentos"] is not None:

        contexto += """
        Forma de Pagamento:
        """

        for forma, valor in dados["top_pagamentos"]:

            forma_formatada = formatar_forma_pagamento(forma)

            contexto += f"""
            - {forma_formatada}: R$ {formatar_moeda(valor)}

            """

    if dados["nota_media"] is not None:
        contexto += f"""
        Nota Média:
        {formatar_decimal(dados["nota_media"])}

        """

    if dados["resumo"] is not None:
        contexto += f"""
        Resumo Executivo:

        === Financeiro ===

        Faturamento: R$ {formatar_moeda(dados["resumo"]["faturamento"])}
        Quantidade de Pedidos: {formatar_inteiro(dados["resumo"]["pedidos"])}
        Ticket Médio: R$ {formatar_moeda(dados["resumo"]["ticket_medio"])}

        === Comercial ===

        Categoria Líder:
        {formatar_categoria(dados["resumo"]['categoria_lider']['categoria'])}
        (R$ {formatar_moeda(dados["resumo"]['categoria_lider']['faturamento'])})

        Estado Líder:
        {formatar_estado(dados["resumo"]['estado_lider']['estado'])}
        (R$ {formatar_moeda(dados["resumo"]['estado_lider']['faturamento'])})

        Forma de Pagamento:
        {formatar_forma_pagamento(dados["resumo"]['pagamento_lider'][0])}
        (R$ {formatar_moeda(dados["resumo"]['pagamento_lider'][1])})

        === Cliente ===

        Nota Média:
        {formatar_decimal(dados["resumo"]['nota_media'])}

        """

    if dados["comparacao_pedido"] is not None:
            contexto += f"""
        Comparação de Quantidade de Pedidos:

        Período 1:
        {dados["comparacao_pedido"]["periodo_1"]}
        Quantidade de Pedidos: {formatar_inteiro(dados["comparacao_pedido"]["pedidos_1"])}
        
        Período 2:
        {dados["comparacao_pedido"]["periodo_2"]}
        Quantidade de Pedidos: {formatar_inteiro(dados["comparacao_pedido"]["pedidos_2"])}

        Variação Absoluta:
        {formatar_inteiro(dados["comparacao_pedido"]["variacao_absoluta"])}

        Variação Percentual:
        {formatar_decimal(dados["comparacao_pedido"]["variacao_percentual"])}%
        
        Tendência:
        {dados["comparacao_pedido"]['tendencia']}

        """
    if dados["comparacao_ticket"] is not None:
            contexto += f"""
        Comparação de Ticket Médio:

        Período 1:
        {dados["comparacao_ticket"]["periodo_1"]}
        Ticket Médio: R$ {formatar_moeda(dados["comparacao_ticket"]["ticket_1"])}

        Período 2:
        {dados["comparacao_ticket"]["periodo_2"]}
        Ticket Médio: R$ {formatar_moeda(dados["comparacao_ticket"]["ticket_2"])}

        Variação Absoluta:
        R$ {formatar_moeda(dados["comparacao_ticket"]["variacao_absoluta"])}

        Variação Percentual:
        {formatar_decimal(dados["comparacao_ticket"]["variacao_percentual"])}%

        Tendência:
        {dados["comparacao_ticket"]['tendencia']}

        """
    
    if dados["comparacao_nota"] is not None:
            contexto += f"""
        Comparação de Nota Média:

        Período 1:
        {dados["comparacao_nota"]["periodo_1"]}
        Nota Média: {formatar_decimal(dados["comparacao_nota"]["nota_1"])}

        Período 2:
        {dados["comparacao_nota"]["periodo_2"]}
        Nota Média: {formatar_decimal(dados["comparacao_nota"]["nota_2"])}

        Variação Absoluta:
        {formatar_decimal(dados["comparacao_nota"]["variacao_absoluta"])}

        Variação Percentual:
        {formatar_decimal(dados["comparacao_nota"]["variacao_percentual"])}%

        Tendência:
        {dados["comparacao_nota"]['tendencia']}

        """
    if dados["analise_financeira"] is not None:
        contexto += f"""
    
    Análise Financeira:

    Período:
    {dados["analise_financeira"] ["periodo"]}

    Faturamento: R$ {formatar_moeda(dados["analise_financeira"]["indicadores"]["faturamento"])}

    Quantidade de Pedidos: {formatar_inteiro(dados["analise_financeira"]["indicadores"]["pedidos"])}

    Ticket Médio: R$ {formatar_moeda(dados["analise_financeira"]["indicadores"]["ticket_medio"])}

    """
    
    if dados["analise_comercial"]  is not None:
        contexto += f"""
        Análise Comercial:

        Período:
        {dados["analise_comercial"]["periodo"]}

        Top Categorias: """

        for categoria in dados["analise_comercial"]["indicadores"]["top_categorias"]:
            contexto += f"""
            - {formatar_categoria(categoria["categoria"])}
  
            Faturamento: R$ {formatar_moeda(categoria["faturamento"])}

        """

        contexto += """

        Top Estados:
        """

        for estado in dados["analise_comercial"]["indicadores"]["top_estados"]:

            contexto += f"""
            - {formatar_estado(estado["estado"])}

            Faturamento: R$ {formatar_moeda(estado["faturamento"])}

        """
        contexto += """

        Top Cidades dos Vendedores:
        """    
        
        for vendedor in dados["analise_comercial"]["indicadores"]["top_vendedores"]:

            contexto += f"""
            - {formatar_cidade(vendedor["cidade_vendedor"])}

            Faturamento: R$ {formatar_moeda(vendedor["faturamento"])}
        """
            
    if dados["analise_satisfacao"] is not None:
        contexto += f"""
    
        Análise de Satisfação:

        Período:
        {dados["analise_satisfacao"]["periodo"]}

        Nota Média:
        {formatar_decimal(dados["analise_satisfacao"]["indicadores"]["nota_media"])}
        """

    return contexto
