from openai import OpenAI

from dotenv import load_dotenv
import json

from tools import tools

from funcoes_calling import executar_tool
from funcoes_contexto import montar_contexto
from funcoes_prompt import (montar_prompt,montar_prompt_resumo,
                            montar_prompt_ranking,
                            montar_prompt_comparacao,
                            montar_prompt_indicador,
                            montar_prompt_analise_financeira,
                            montar_prompt_analise_comercial,
                            montar_prompt_analise_satisfacao,
                            montar_prompt_generico)

from funcoes_dados import inicializar_contexto
from funcoes_interpretacao import montar_prompt_interpretacao
import os

print(os.path.abspath(__file__))
# ==========================
# CONFIGURAÇÃO
# ==========================

load_dotenv()

client = OpenAI()

historico_contexto = []

DEBUG = True

def responder(pergunta):
    
    print(">>> RESPONDER DO MAIN.PY <<<")

    prompt_interpretacao = montar_prompt_interpretacao(
    pergunta,
    historico_contexto
    )
    # GPT
    response = client.responses.create(
    model="gpt-5.5",
    input=prompt_interpretacao,
    tools=tools
    )

    # ==================================
    # Processa mensagens e Function Calling
    # ==================================

    tem_function_call = any(
    item.type == "function_call"
    for item in response.output
    )

    dados = inicializar_contexto(pergunta)

    for item in response.output:

        if DEBUG:
            print("\nTIPO:", item.type)

        # ----------------------------------------------------
        # MENSAGENS SEM USO DE FERRAMENTAS
        # ----------------------------------------------------

        if item.type == "message":

            if not tem_function_call:

                print("\nMENSAGEM DO GPT:")
                print(response.output_text)

            continue

        # ----------------------------------------------------
        # FUNCTION CALLING
        # ----------------------------------------------------

        elif item.type == "function_call":
            
            if DEBUG:
                print("Função escolhida:", item.name)
                print("Argumentos:", item.arguments)

            argumentos = json.loads(item.arguments)

            resultado = executar_tool(
                    item,
                    argumentos,
                    historico_contexto
                )

            dados.update(resultado)
            
            print("\n===== DADOS =====")
            print(dados)
            print("=================\n")

            contexto = montar_contexto(dados)
            
            # ======================================================
            # Classificação da pergunta
            # ======================================================

            possui_resumo = dados["resumo"] is not None

            possui_ranking = (
                dados["top_categorias"] is not None or
                dados["top_estados"] is not None or
                dados["top_cidades_vendedores"] is not None or
                dados["top_pagamentos"] is not None
            )

            possui_comparacao = (
                dados["comparacao"] is not None or
                dados["comparacao_pedido"] is not None or
                dados["comparacao_ticket"] is not None or
                dados["comparacao_nota"] is not None
            )

            possui_indicador = (
                dados["faturamento"] is not None or
                dados["quantidade_pedidos"] is not None or
                dados["ticket_medio"] is not None or
                dados["nota_media"] is not None
            )

            possui_analise_fin =(
                dados["analise_financeira"] is not None   
            )

            possui_analise_com =(
                dados["analise_comercial"] is not None 
            )

            possui_analise_satif =(
                dados["analise_satisfacao"] is not None 
            )

            if possui_resumo:

                prompt = montar_prompt_resumo(contexto)

            elif possui_ranking:

                prompt = montar_prompt_ranking(contexto)

            elif possui_comparacao:
            
                prompt = montar_prompt_comparacao(contexto)
            
            elif possui_indicador:

                prompt = montar_prompt_indicador(contexto)

            elif possui_analise_fin:
                prompt = montar_prompt_analise_financeira(contexto)

            elif possui_analise_com:
                prompt = montar_prompt_analise_comercial(contexto)

            elif possui_analise_satif:
                prompt = montar_prompt_analise_satisfacao(contexto)

            else:

                prompt = montar_prompt_generico(contexto)

            resposta_final = client.responses.create(
            model="gpt-5.5",
            input=prompt
            )
            
            print("\n===== RESPOSTA FINAL =====")
            print(resposta_final.output_text)
            print("==========================\n")

            return resposta_final.output_text

if __name__ == "__main__":

    while True:

        pergunta = input("\nFaça sua pergunta: ")

        if pergunta.lower() == "sair":
            break

        resposta = responder(pergunta)
    
        print("\nRESPOSTA FINAL:")
        print(resposta)
