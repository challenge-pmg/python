from app import crud
from app.models import create_tables


def seed() -> None:
    """Popula o banco SQLite com registros de exemplo."""
    create_tables()
    if crud.list_pacientes():
        print("O banco ja possui pacientes cadastrados. Seed ignorada.")
        return

    sample = [
        ("Ana Silva", 28, "Campinas", "19998887777"),
        ("Bruno Souza", 34, "Sao Paulo", "11999991111"),
        ("Carla Pereira", 22, "Santos", "13988882222"),
        ("Diego Alves", 41, "Campinas", "19997776666"),
        ("Elisa Mendes", 30, "Salvador", "71999993333"),
    ]
    for i in range(1, 21):
        nome, idade, cidade, telefone = sample[(i - 1) % len(sample)]
        crud.create_paciente(f"{nome} #{i}", idade, cidade, telefone)
    print("Seed aplicada com 20 pacientes.")


if __name__ == "__main__":
    seed()
