# -*- coding: utf-8 -*-
from crud.consulta_crud import (criar_consulta, listar_consultas, atualizar_consulta,
                                excluir_consulta, consultas_por_status, consultas_em_tuplas,
                                consultas_matriz, imprimir_matriz)
from utils.validators import input_nao_vazio

def menu_consultas() -> None:
    while True:
        print("""
===== CONSULTAS =====
1. Agendar
2. Listar
3. Atualizar
4. Excluir
5. Filtrar por status
6. Ver como tuplas (id, pac, prof, data/hora)
7. Ver como matriz (lista de listas)
0. Voltar
""")
        opc = input("Escolha: ").strip()
        if opc == "1":
            criar_consulta()
        elif opc == "2":
            listar_consultas()
        elif opc == "3":
            atualizar_consulta()
        elif opc == "4":
            excluir_consulta()
        elif opc == "5":
            status = input_nao_vazio("Status (AGENDADA/REALIZADA/CANCELADA/FALTOU): ").upper()
            resultado = consultas_por_status(status)
            print(f"\n🔎 {len(resultado)} consulta(s) com status {status}:")
            for c in resultado:
                print(f"- {c['id']}: Pac {c['id_paciente']}, Prof {c['id_profissional']}, {c['data_hora']} ({c['tipo']})")
            print()
        elif opc == "6":
            print("\n📦 Tuplas:", consultas_em_tuplas(), "\n")
        elif opc == "7":
            print()
            imprimir_matriz(consultas_matriz())
            print()
        elif opc == "0":
            break
        else:
            print("Opção inválida!")
