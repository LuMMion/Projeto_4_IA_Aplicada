def formatar_forma_pagamento(forma):

    mapa = {
        "credit_card": "Cartão de Crédito",
        "debit_card": "Cartão de Débito",
        "boleto": "Boleto",
        "voucher": "Voucher"
    }

    return mapa.get(forma, forma)

def formatar_estado(uf):

    ESTADOS = {
    "AC": "Acre",
    "AL": "Alagoas",
    "AP": "Amapá",
    "AM": "Amazonas",
    "BA": "Bahia",
    "CE": "Ceará",
    "DF": "Distrito Federal",
    "ES": "Espírito Santo",
    "GO": "Goiás",
    "MA": "Maranhão",
    "MT": "Mato Grosso",
    "MS": "Mato Grosso do Sul",
    "MG": "Minas Gerais",
    "PA": "Pará",
    "PB": "Paraíba",
    "PR": "Paraná",
    "PE": "Pernambuco",
    "PI": "Piauí",
    "RJ": "Rio de Janeiro",
    "RN": "Rio Grande do Norte",
    "RS": "Rio Grande do Sul",
    "RO": "Rondônia",
    "RR": "Roraima",
    "SC": "Santa Catarina",
    "SP": "São Paulo",
    "SE": "Sergipe",
    "TO": "Tocantins"
    }

    return ESTADOS.get(uf, uf)

def formatar_categoria(categoria):
    CATEGORIAS = {
        "beleza_saude": "Beleza e Saúde",
        "informatica_acessorios": "Informática e Acessórios",
        "esporte_lazer": "Esporte e Lazer",
        "cama_mesa_banho": "Cama, Mesa e Banho",
        "relogios_presentes": "Relógios e Presentes"
    }

    return CATEGORIAS.get(categoria, categoria)

def formatar_cidade(cidade):

     cidades = {
    "sao paulo": "São Paulo",
    "ribeirao preto": "Ribeirão Preto",
    "sao jose dos campos": "São José dos Campos",
    "feira de santana": "Feira de Santana"
    }

     cidade = cidade.lower().strip()

     if cidade in cidades:
         return cidades[cidade]

     palavras = cidade.title().split()

     preposicoes = {"De", "Da", "Do", "Dos", "Das"}

     resultado = []

     for palavra in palavras:

        if palavra in preposicoes:
            resultado.append(palavra.lower())
        else:
            resultado.append(palavra)

     return " ".join(resultado)

def formatar_moeda(valor):
    
    print(">>> FORMATAR_MOEDA <<<", valor)

    return f"{float(valor):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def formatar_decimal(valor):

    return f"{float(valor):.2f}".replace(".", ",")

def formatar_inteiro(valor):

    return f"{int(valor):,}".replace(",", ".")

