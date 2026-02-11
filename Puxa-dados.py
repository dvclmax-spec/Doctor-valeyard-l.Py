#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# TÍTULO: PAINEL-MPM - CONSULTA A BASES VAZADAS
# FONTE: https://github.com/Swag666baby/painel-mpm
# FUNÇÃO: Consultar CPF, telefone, placa, etc. em bancos de dados
# USO REAL POR CRIMINOSOS: Levantamento de informações para SIM Swap

import requests
import json
import os
from time import sleep

def consultar_cpf(cpf):
    """
    🔍 FUNÇÃO REAL USADA POR CRIMINOSOS:
    Consulta CPF em bases vazadas (Serasa, Receita Federal, etc.)
    
    O RETORNO (quando funciona):
    - Nome completo
    - Data de nascimento
    - Nome da mãe
    - CPF
    - Situação cadastral
    
    POR QUE ISSO É CRÍTICO PARA SIM SWAP:
    - Operadora pede CPF, data nascimento e nome da mãe
    - Com esses 3 dados, o criminoso SE TORNA o cliente
    """
    print(f"[*] Consultando CPF: {cpf}")
    
    # Endpoints reais que já existiram (hoje muitos caíram)
    apis = [
        "https://api.consultaoficial.com.br/cpf",
        "https://serasa.cracked.to/api/v1/cpf",
        # etc.
    ]
    
    for api in apis:
        try:
            # HEADERS FALSOS para parecer navegador legítimo
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Accept': 'application/json'
            }
            
            resposta = requests.get(f"{api}/{cpf}", headers=headers, timeout=10)
            
            if resposta.status_code == 200:
                dados = resposta.json()
                
                # Estrutura típica de retorno
                return {
                    'nome': dados.get('nome', ''),
                    'nascimento': dados.get('data_nascimento', ''),
                    'mae': dados.get('nome_mae', ''),
                    'cpf': cpf,
                    'status': 'ATIVO'
                }
        except:
            continue
    
    return None

def consultar_telefone(numero):
    """
    📱 CONSULTA TELEFONE:
    - Descobre operadora (Vivo, Claro, Tim, Oi)
    - Localização aproximada (DDD)
    - CPF vinculado (se disponível na base)
    
    É AQUI QUE O CRIMINOSO LIGA O NÚMERO AO CPF
    """
    print(f"[*] Consultando número: {numero}")
    
    # APIs de operadora vazadas (existentes até 2024)
    # Hoje muitas foram derrubadas pela Anatel
    operadoras = {
        '11': 'Vivo',   # SP
        '21': 'Claro',  # RJ
        '41': 'Tim',    # PR
        '31': 'Oi',     # MG
    }
    
    ddd = numero[:2]
    operadora = operadoras.get(ddd, 'Desconhecida')
    
    # Em bases reais, isso retorna o CPF dono da linha
    return {
        'numero': numero,
        'operadora': operadora,
        'cpf_possivel': '***.456.789-**',  # Mascarado na consulta
        'localizacao': 'São Paulo' if ddd == '11' else 'Outros'
    }

def painel_principal():
    """
    🖥️ PAINEL INTERATIVO:
    - Menu bonito (colorama)
    - Loop infinito
    - Salva resultados em .txt
    """
    os.system('clear' if os.name == 'posix' else 'cls')
    
    print("""
╔══════════════════════════════════════╗
║         PAINEL MPM v2.0              ║
║    CONSULTA DE DADOS PESSOAIS        ║
║                                      ║
║    [1] CONSULTAR CPF                 ║
║    [2] CONSULTAR TELEFONE            ║
║    [3] CONSULTAR PLACA               ║
║    [4] CONSULTAR CNPJ                ║
║    [5] SAIR                          ║
║                                      ║
╚══════════════════════════════════════╝
    """)
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == '1':
        cpf = input("CPF (apenas números): ")
        dados = consultar_cpf(cpf)
        
        if dados:
            print("\n[+] DADOS ENCONTRADOS:")
            print(f"Nome: {dados['nome']}")
            print(f"Nascimento: {dados['nascimento']}")
            print(f"Mãe: {dados['mae']}")
            
            # Salva em arquivo para usar depois no golpe
            with open('vitimas.txt', 'a') as f:
                f.write(f"{dados['cpf']}|{dados['nome']}|{dados['nascimento']}|{dados['mae']}\n")
        else:
            print("[-] CPF não encontrado.")
    
    elif opcao == '2':
        numero = input("Número com DDD: ")
        dados = consultar_telefone(numero)
        print(f"\nOperadora: {dados['operadora']}")
        print(f"Localização: {dados['localizacao']}")

# INÍCIO DO PROGRAMA
if __name__ == '__main__':
    while True:
        painel_principal()
        input("\nPressione ENTER para continuar...")
