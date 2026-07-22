from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

historico_contexto = []

tools = [

    {
        "type": "function",
        "name": "obter_faturamento_mes",
        "description": """
        Utilize esta função APENAS para consultas de faturamento mensal,
        receita mensal ou valor vendido no mês.
        Utilize EXCLUSIVAMENTE quando o usuário solicitar apenas o faturamento de um 
        período.

        Não utilize para ticket médio, quantidade de pedidos,
        clientes, produtos ou qualquer outro indicador.
        Não utilize quando o usuário solicitar análise financeira, resumo financeiro,
        visão consolidada ou múltiplos indicadores.

        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes": {
                    "type": "integer",
                    "description": "Número do mês entre 1 e 12"
                },
                "ano": {
                    "type": "integer",
                    "description": "Ano da consulta"
                }
            },
            "required": ["mes", "ano"]
        }
    },

    {
        "type": "function",
        "name": "obter_quantidade_pedidos_mes",
        "description": """
        Utilize esta função apenas para consultas relacionadas a:
        - quantidade de pedidos
        - pedidos
        - volume de pedidos
        - pedidos por mês

        Não utilize esta função para:
        - comparação entre períodos
        - crescimento
        - queda
        - evolução
        - variação percentual

        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes": {
                    "type": "integer",
                    "description": "Número do mês entre 1 e 12"
                },
                "ano": {
                    "type": "integer",
                    "description": "Ano da consulta"
                }
            },
            "required": ["mes", "ano"]
        }
    },

    {
        "type": "function",
        "name": "obter_ticket_medio_mes",
        "description": """
        Utilize esta função para consultas relacionadas a ticket médio mensal.

        Exemplos:
        - Qual foi o ticket médio de março de 2018?
        - Quanto foi o ticket médio em novembro de 2017?
        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes": {
                    "type": "integer",
                    "description": "Número do mês entre 1 e 12"
                },
                "ano": {
                    "type": "integer",
                    "description": "Ano da consulta"
                }
            },
            "required": ["mes", "ano"]
        }
    },

    {
        "type": "function",
        "name": "obter_comparacao_faturamento",
        "description": """
        Utilize esta função para comparar o faturamento entre dois meses.

        - comparação de faturamento entre períodos;
        - crescimento ou queda do faturamento;
        - evolução do faturamento ao longo do tempo;
        - variação percentual do faturamento;
        - desempenho financeiro entre dois períodos.

        Exemplos:
        - Compare o faturamento de março e abril de 2018.
        - O faturamento cresceu entre março e abril?
        - Houve aumento nas vendas entre os períodos?
        - Como evoluiu o faturamento no período?
        - Qual foi a variação do faturamento entre os meses analisados?
        - Março teve desempenho melhor que abril?
        - O faturamento aumentou ou diminuiu?

        Não utilize esta função para:
        - quantidade de pedidos;
        - ticket médio;
        - categorias;
        - estados;
        - vendedores;
        - formas de pagamento;
        - avaliações dos clientes;
        - resumos executivos.

        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes1": {
                    "type": "integer",
                    "description": "Primeiro mês da comparação."
                },
                "ano1": {
                    "type": "integer",
                    "description": "Ano do primeiro mês."
                },
                "mes2": {
                    "type": "integer",
                    "description": "Segundo mês da comparação."
                },
                "ano2": {
                    "type": "integer",
                    "description": "Ano do segundo mês."
                }
            },
            "required": [
                "mes1",
                "ano1",
                "mes2",
                "ano2"
            ]
        }
    },

    {
        "type": "function",
        "name": "obter_top_categorias_mes",
        "description": """
        Utilize esta função para consultas relacionadas a:

        - categorias com maior faturamento
        - top categorias
        - categorias mais relevantes
        - ranking de categorias
        - categorias mais vendidas

        Exemplos:
        - Quais foram as categorias com maior faturamento em março de 2018?
        - Mostre o top 5 categorias de abril de 2018.
        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes": {
                    "type": "integer",
                    "description": "Número do mês entre 1 e 12"
                },
                "ano": {
                    "type": "integer",
                    "description": "Ano da consulta"
                }
            },
            "required": ["mes", "ano"]
        }
    },

    {
        "type": "function",
        "name": "obter_top_estados_mes",
        "description": """
        Utilize esta função para consultas relacionadas a:

        - estados com maior faturamento
        - top estados
        - ranking de estados
        - estados com maior receita
        - estados que lideraram o faturamento
        - distribuição geográfica das vendas

        Exemplos:
        - Quais foram os estados com maior faturamento em março de 2018?
        - Mostre o top 5 estados de abril de 2018.
        - Quais estados lideraram as vendas em março de 2018?
        - Qual estado teve maior faturamento em abril de 2018?

        Não utilize esta função para:
        - categorias de produtos
        - vendedores
        - ticket médio
        - quantidade de pedidos
        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes": {
                    "type": "integer",
                    "description": "Número do mês entre 1 e 12"
                },
                "ano": {
                    "type": "integer",
                    "description": "Ano da consulta"
                }
            },
            "required": ["mes", "ano"]
        }
    },

    {
        "type": "function",
        "name": "obter_top_cidades_vendedores_mes",
        "description": """
        Utilize esta função para consultas relacionadas a:

        - cidades dos vendedores com maior faturamento
        - origem geográfica dos vendedores com maior faturamento
        - top cidades dos vendedores
        - cidades que concentram vendedores de maior receita
        - cidades dos vendedores que lideraram as vendas
        - distribuição geográfica dos vendedores

        Exemplos:
        - Quais cidades concentraram os vendedores com maior faturamento em março de 2018?
        - Mostre o top 5 cidades dos vendedores em abril de 2018.
        - De onde vieram os vendedores que mais venderam em março de 2018?
        - Quais cidades dos vendedores lideraram as vendas em março de 2018?
        - Qual cidade concentrou os vendedores com maior faturamento em abril de 2018?

        Não utilize esta função para:
        - categorias de produtos
        - vendedores individuais
        - ticket médio
        - quantidade de pedidos
        - estados dos clientes
        - faturamento mensal total
  
        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes": {
                    "type": "integer",
                    "description": "Número do mês entre 1 e 12"
                },
                "ano": {
                    "type": "integer",
                    "description": "Ano da consulta"
                }
            },
            "required": ["mes", "ano"]
        }
    }
    ,
    {
        "type": "function",
        "name": "obter_top_pagamentos_mes",
        "description": """
        Utilize esta função para consultas relacionadas a:

        - formas de pagamento com maior faturamento;
        - meios de pagamento predominantes;
        - ranking dos meios de pagamento;
        - distribuição do faturamento por forma de pagamento;
        - formas de pagamento mais utilizadas no período.

        Exemplos:
        - Qual foi a forma de pagamento predominante em março de 2018?
        - Quais meios de pagamento lideraram as vendas?
        - Como os clientes preferiram pagar?
        - Como os clientes pagaram?
        - Cartão liderou as vendas?
        - Houve predominância de boleto ou cartão?
        - Quais formas de pagamento tiveram maior participação no faturamento?

        Não utilize esta função para:
        - ticket médio;
        - quantidade de pedidos;
        - categorias de produtos;
        - estados;
        - vendedores;
        - avaliações dos clientes;
        - parcelamento médio.
        - quantidade média de parcelas
        - comportamento de parcelamento
        - análise do número de parcelas

        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes": {
                    "type": "integer",
                    "description": "Número do mês entre 1 e 12"
                },
                "ano": {
                    "type": "integer",
                    "description": "Ano da consulta"
                }
            },
            "required": ["mes", "ano"]
        }
    },

    {
        "type": "function",
        "name": "obter_nota_media_mes",
        "description": """
        Utilize esta função para consultas relacionadas a:

        - nota média dos clientes
        - satisfação dos clientes
        - avaliação média
        - nível de satisfação
        - experiência dos clientes

        Exemplos:
        - Qual foi a nota média dos clientes em março de 2018?
        - Os clientes ficaram satisfeitos no período?
        - Como foi a avaliação média dos clientes?
        - A satisfação dos clientes foi alta ou baixa?
        - Como os clientes avaliaram suas compras?

        Não utilize esta função para:
        - faturamento
        - quantidade de pedidos
        - categorias
        - estados
        - vendedores
        - formas de pagamento
        - análise textual dos comentários

        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes": {
                    "type": "integer",
                    "description": "Número do mês entre 1 e 12"
                },
                "ano": {
                    "type": "integer",
                    "description": "Ano da consulta"
                }
            },
            "required": ["mes", "ano"]
        }
    }
    ,
    {
        "type": "function",
        "name": "obter_resumo_executivo_mes",
        "description": """
        Utilize EXCLUSIVAMENTE quando o usuário solicitar
        um resumo executivo ou uma visão geral
        baseada em múltiplas áreas do negócio.

        O resumo executivo pode combinar
        informações financeiras,
        comerciais,
        satisfação,
        categorias,
        estados
        e demais indicadores disponíveis.



        Não utilize esta função quando o usuário solicitar
        uma análise específica de apenas uma área.

        Exemplos:

        Resumo executivo.

        Panorama geral.

        Visão geral do negócio.

        Resumo do período.

        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes": {
                    "type": "integer",
                    "description": "Número do mês entre 1 e 12"
                },
                "ano": {
                    "type": "integer",
                    "description": "Ano da consulta"
                }
            },
            "required": ["mes", "ano"]
        }
    }
    ,
    {
        "type": "function",
        "name": "obter_comparacao_pedidos",
        "description": """
        Utilize esta função EXCLUSIVAMENTE quando o usuário solicitar
        comparações relacionadas à quantidade de pedidos entre dois períodos.

        - comparação entre dois períodos;
        - crescimento ou queda entre meses;
        - evolução entre períodos;
        - aumento ou redução da quantidade de pedidos;
        - comparação de meses;
        - comparação de anos;
        - variação entre dois períodos.
        - Sempre prefira esta função quando a pergunta envolver
          dois meses, dois anos ou qualquer comparação entre períodos.

        Exemplos:
        - Compare a quantidade de pedidos entre março e abril de 2018.
        - O número de pedidos aumentou entre os períodos?
        - Houve crescimento no volume de pedidos?
        - Como evoluiu a quantidade de pedidos?
        - Qual foi a variação da quantidade de pedidos entre os meses analisados?
        - Março teve mais pedidos que abril?
        - O volume de pedidos aumentou ou diminuiu?
        - O desempenho em pedidos melhorou?
        - Compare março com abril.

        Não utilize esta função para:
        - faturamento;
        - ticket médio;
        - categorias de produtos;
        - estados;
        - cidades dos vendedores;
        - formas de pagamento;
        - avaliações dos clientes;
        - resumos executivos
        - consultas de um único período sobre quantidade de pedidos.

        """,
        "parameters": {
            "type": "object",
            "properties": {
                "ano1": {
                    "type": "integer",
                    "description": "Ano do primeiro período da comparação"
                },
                "mes1": {
                    "type": "integer",
                    "description": "Número do primeiro mês entre 1 e 12"
                },
                "ano2": {
                    "type": "integer",
                    "description": "Ano do segundo período da comparação"
                },
                "mes2": {
                    "type": "integer",
                    "description": "Número do segundo mês entre 1 e 12"
                }
            },
            "required": [
                "ano1",
                "mes1",
                "ano2",
                "mes2"
            ]
        }
    },

    {
        "type": "function",
        "name": "obter_comparacao_ticket_medio",
        "description": """
        Utilize esta função EXCLUSIVAMENTE quando o usuário solicitar
        comparações relacionadas ao ticket médio entre dois períodos.

        Utilize esta função para:
        - comparação do ticket médio entre períodos;
        - crescimento ou queda do ticket médio;
        - evolução do ticket médio;
        - aumento ou redução do ticket médio;
        - variação percentual do ticket médio.

        Sempre prefira esta função quando a pergunta envolver
        dois meses, dois anos ou qualquer comparação entre períodos.

        Exemplos:
        - Compare o ticket médio entre março e abril de 2018.
        - O ticket médio aumentou?
        - Houve crescimento no ticket médio?
        - Como evoluiu o ticket médio?
        - Qual foi a variação do ticket médio entre os períodos?
        - Março teve ticket médio maior que abril?

        Não utilize esta função para:
        - faturamento;
        - quantidade de pedidos;
        - categorias;
        - estados;
        - cidades dos vendedores;
        - formas de pagamento;
        - avaliações dos clientes;
        - resumos executivos;
        - consultas de um único período sobre ticket médio.
        """,
        "parameters": {
            "type": "object",
            "properties": {
                "ano1": {
                    "type": "integer",
                    "description": "Ano do primeiro período"
                },
                "mes1": {
                    "type": "integer",
                    "description": "Mês do primeiro período"
                },
                "ano2": {
                    "type": "integer",
                    "description": "Ano do segundo período"
                },
                "mes2": {
                    "type": "integer",
                    "description": "Mês do segundo período"
                }
            },
            "required": [
                "ano1",
                "mes1",
                "ano2",
                "mes2"
            ]
        }
    },

    {
        "type": "function",
        "name": "obter_comparacao_nota_media",
        "description": """
        Utilize esta função EXCLUSIVAMENTE quando o usuário solicitar
        comparações relacionadas à nota média de avaliação dos clientes
        entre dois períodos.

        Utilize esta função para:
        - comparação da nota média entre períodos;
        - crescimento ou queda da nota média;
        - evolução da satisfação dos clientes;
        - aumento ou redução da nota média;
        - variação da nota média entre períodos;
        - comparação da satisfação dos clientes.

        Sempre prefira esta função quando a pergunta envolver
        dois meses, dois anos ou qualquer comparação entre períodos.

        Exemplos:
        - Compare a nota média entre março e abril de 2018.
        - A satisfação dos clientes aumentou entre março e abril?
        - Houve melhora na nota média?
        - Como evoluiu a avaliação dos clientes?
        - Qual foi a variação da nota média entre os períodos?
        - Março teve nota média maior que abril?
        - Os clientes ficaram mais satisfeitos em abril?
        - A satisfação dos clientes melhorou?
        - Os clientes avaliaram melhor as compras?
        - A experiência dos clientes foi melhor em abril?

        Não utilize esta função para:
        - faturamento;
        - quantidade de pedidos;
        - ticket médio;
        - categorias de produtos;
        - estados;
        - cidades dos vendedores;
        - formas de pagamento;
        - resumos executivos;
        - consultas de um único período sobre nota média.

        """,
        "parameters": {
            "type": "object",
            "properties": {
                "ano1": {
                    "type": "integer",
                    "description": "Ano do primeiro período"
                },
                "mes1": {
                    "type": "integer",
                    "description": "Mês do primeiro período"
                },
                "ano2": {
                    "type": "integer",
                    "description": "Ano do segundo período"
                },
                "mes2": {
                    "type": "integer",
                    "description": "Mês do segundo período"
                }
            },
            "required": [
                "ano1",
                "mes1",
                "ano2",
                "mes2"
            ]
        }
    },

    {
        "type": "function",
        "name": "obter_analise_financeira",
        "description": """
        Utilize esta função EXCLUSIVAMENTE quando o usuário solicitar
        uma visão consolidada dos principais indicadores financeiros
        de um único período.
        Utilize quando a resposta depender da combinação de faturamento, 
        pedidos e ticket médio.

        Esta funcionalidade reúne indicadores de:

        - faturamento
        - quantidade de pedidos
        - ticket médio

        em uma única consulta estruturada.

        Sempre prefira esta função quando o usuário solicitar
        uma visão consolidada do desempenho financeiro
        de um único período.

        Exemplos:
        - Como foi o desempenho financeiro de março de 2018?
        - Faça uma análise financeira do período.
        - Como foram as vendas em março?
        - Quais são os principais indicadores financeiros?
        - Faça um resumo financeiro.
        - Como está o desempenho financeiro do mês?
        - Como está o financeiro deste mês?
        - Como foi o resultado financeiro?
        - Faça uma visão geral do mês.
        - Resuma os indicadores financeiros.

        Não utilize esta função para:
        - categoria de produtos
        - estado ou cidade
        - satisfação dos clientes
        - nota média
        - formas de pagamento
        - comparações entre períodos

        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes": {
                    "type": "integer",
                    "description": "Número do mês entre 1 e 12"
                },
                "ano": {
                    "type": "integer",
                    "description": "Ano da consulta"
                }
            },
            "required": ["mes","ano"]
        }
    },

    {
        "type": "function",
        "name": "obter_analise_comercial",
        "description": """
        Utilize esta função EXCLUSIVAMENTE quando o usuário solicitar
        uma visão consolidada do desempenho comercial de um único período.
        Utilize EXCLUSIVAMENTE quando o usuário solicitar
        uma análise comercial.
        Mesmo que mencione desempenho,
        resultado,
        vendas,
        categorias,
        estados,
        mercado,
        regiões...

        Esta funcionalidade reúne informações sobre:

        - categorias com maior faturamento
        - estados com maior faturamento
        - cidades dos vendedores com maior faturamento

        Utilize esta função para:

        - análise comercial
        - desempenho comercial
        - comportamento comercial
        - principais indicadores comerciais
        - destaques comerciais
        - panorama comercial

        Exemplos:

        - Faça uma análise comercial de março de 2018.
        - Como foi o desempenho comercial do mês?
        - Quais foram os destaques comerciais?
        - Como foi o comportamento comercial do período?
        - Faça uma visão comercial de março de 2018.

        Não utilize esta função para:

        - faturamento
        - ticket médio
        - quantidade de pedidos
        - nota média
        - formas de pagamento
        - comparações entre períodos

        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes": {
                    "type": "integer",
                    "description": "Número do mês entre 1 e 12"
                },
                "ano": {
                    "type": "integer",
                    "description": "Ano da consulta"
                }
            },
            "required": ["mes","ano"]
        }
    }
    ,
    {
        "type": "function",
        "name": "obter_analise_satisfacao",
        "description": """
        Utilize esta função EXCLUSIVAMENTE quando o usuário solicitar
        uma análise da satisfação dos clientes
        em um único período.

        Esta funcionalidade reúne o principal indicador de satisfação
        dos clientes.

        Utilize esta função para:

        - satisfação dos clientes
        - experiência dos clientes
        - avaliação dos clientes
        - percepção dos clientes
        - nível de satisfação

        Exemplos:

        - Como foi a satisfação dos clientes?
        - Faça uma análise da satisfação.
        - Como os clientes avaliaram suas compras?
        - Como foi a experiência dos clientes?
        - Faça uma análise da satisfação dos clientes de março de 2018.
        - Qual foi a nota média dos clientes?

        Não utilize esta função para:

        - faturamento
        - categorias
        - estados
        - vendedores
        - comparações entre períodos

        """,
        "parameters": {
            "type": "object",
            "properties": {
                "mes": {
                    "type": "integer",
                    "description": "Número do mês entre 1 e 12"
                },
                "ano": {
                    "type": "integer",
                    "description": "Ano da consulta"
                }
            },
            "required": ["mes","ano"]
        }
    }
]

def responder(pergunta):

    faturamento = None
    quantidade_pedidos = None
    ticket_medio = None
    comparacao = None
    top_categorias = None
    top_estados = None
    top_cidades_vendedores = None
    top_pagamentos = None
    nota_media = None
    resumo = None
    comparacao_pedido = None
    comparacao_ticket = None
    comparacao_nota = None
    analise_financeira = None
    analise_comercial = None
    analise_satisfacao = None

    response = client.responses.create(
    model="gpt-5.5",
    input=f"""
    Pergunta atual:
    {pergunta}