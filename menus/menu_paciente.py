# -*- coding: utf-8 -*-
from crud.paciente_crud import (criar_paciente, listar_pacientes, atualizar_paciente,
                                excluir_paciente, filtrar_pacientes_por_status,
                                pacientes_em_tuplas)
from utils.validators import input_nao_vazio

def menu_pacientes() -> None:
    while True:
        print("""
===== PACIENTES =====
1. Cadastrar
2. Listar
3. Atualizar
4. Excluir
5. Filtrar por status
6. Ver como lista de tuplas (id, nome, cpf)
0. Voltar
""")
        opc = input("Escolha: ").strip()
        if opc == "1":
            criar_paciente()
        elif opc == "2":
            listar_pacientes()
        elif opc == "3":
            atualizar_paciente()
        elif opc == "4":
            excluir_paciente()
        elif opc == "5":
            status = input_nao_vazio("Status (ATIVO/INATIVO/FALECIDO): ").upper()
            resultado = filtrar_pacientes_por_status(status)
            print(f"\n🔎 {len(resultado)} paciente(s) com status {status}:")
            for p in resultado:
                print(f"- {p['id']}: {p['nome']} ({p['cpf']})")
            print()
        elif opc == "6":
            tuplas = pacientes_em_tuplas()
            print("\n📦 Lista de tuplas:", tuplas, "\n")
        elif opc == "0":
            break
        else:
            print("Opção inválida!")
