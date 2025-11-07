from app import crud
from app.models import create_tables

def seed():
    create_tables()
    sample = [
        ("Ana Silva", 28, "Campinas", "19998887777"),
        ("Bruno Souza", 34, "São Paulo", "11999991111"),
        ("Carla Pereira", 22, "Santos", "13988882222"),
        ("Diego Alves", 41, "Campinas", "19997776666"),
        ("Elisa Mendes", 30, "Salvador", "71999993333"),
    ]
    # repetir para 20 registros
    for i in range(1, 21):
        nome = f"{sample[(i-1) % len(sample)][0]} #{i}"
        idade = sample[(i-1) % len(sample)][1]
        cidade = sample[(i-1) % len(sample)][2]
        telefone = sample[(i-1) % len(sample)][3]
        crud.create_paciente(nome, idade, cidade, telefone)
    print("Seed aplicada com 20 pacientes.")

if __name__ == "__main__":
    seed()