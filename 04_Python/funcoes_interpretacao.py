def montar_prompt_interpretacao(
    pergunta,
    historico_contexto
):

    return f"""

    Pergunta atual:
    {pergunta}

    Histórico recente:
    {historico_contexto}

    Se o usuário utilizar expressões como:
    - "o mesmo período"
    - "o anterior"
    - "os dois"
    - "compare"
    - "no período"
    - "nesse período"
    - "naquele período"
    - "anteriormente"

    utilize o histórico recente para inferir o contexto temporal.
    """