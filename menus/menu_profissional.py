# -*- coding: utf-8 -*-
from crud.profissional_crud import (criar_profissional, listar_profissionais,
                                    atualizar_profissional, excluir_profissional)

def menu_profissionais() -> None:
    while True:
        print("""
===== PROFISSIONAIS =====
1. Cadastrar
2. Listar
3. Atualizar
4. Excluir
0. Voltar
""")
        opc = input("Escolha: ").strip()
        if opc == "1":
            criar_profissional()
        elif opc == "2":
            listar_profissionais()
        elif opc == "3":
            atualizar_profissional()
        elif opc == "4":
            excluir_profissional()
        elif opc == "0":
            break
        else:
            print("Opção inválida!")
