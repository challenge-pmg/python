# -*- coding: utf-8 -*-
from db.database import seed_exemplos
from menus.menu_paciente import menu_pacientes
from menus.menu_profissional import menu_profissionais
from menus.menu_consulta import menu_consultas

def main() -> None:
    seed_exemplos()
    while True:
        print("""
================= CHALLENGE 2025 - SPRINT 3 (PYTHON) =================
1. Pacientes
2. Profissionais
3. Consultas
9. Ajuda (o que mostrar no vídeo)
0. Sair
======================================================================
""")
        opc = input("Escolha: ").strip()
        if opc == "1":
            menu_pacientes()
        elif opc == "2":
            menu_profissionais()
        elif opc == "3":
            menu_consultas()
        elif opc == "9":
            print("""
DICAS PARA O VÍDEO (até 5 min):
- Mostrar o MENU e SUBMENUS.
- Cadastrar 1 paciente (validação CPF/sexo/data).
- Atualizar o status de um paciente.
- Cadastrar 1 profissional (e-mail válido, tipo).
- Agendar 1 consulta TELECONSULTA (mostrar regra do link).
- Listar consultas e depois exibir como TUPLAS e como MATRIZ (lista de listas).
- Mostrar um erro tratado (ex.: tentar excluir paciente com consulta).
- Encerrar.
""")
        elif opc == "0":
            print("Até mais! 👋")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
