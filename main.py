import json
import os

from usuario import Usuario
from database import MongoCRUD


def carregar_usuarios_json(caminho_arquivo):
    """
    Lê o arquivo JSON e retorna os dados
    """

    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def main():

    # ==========================================
    # CONEXÃO COM MONGODB
    # ==========================================

    crud = MongoCRUD()

    # ==========================================
    # LIMPA COLLECTION
    # ==========================================

    crud.collection.delete_many({})

    print("⚠️ Collection limpa!\n")

    # ==========================================
    # CAMINHO DO JSON
    # ==========================================

    caminho_json = os.path.join(
        os.path.dirname(__file__),
        "usuarios.json"
    )

    # ==========================================
    # CARREGAR DADOS DO JSON
    # ==========================================

    dados_usuarios = carregar_usuarios_json(caminho_json)

    # ==========================================
    # CREATE
    # ==========================================

    print("========== CREATE ==========\n")

    for item in dados_usuarios:

        usuario = Usuario(
            nome=item["nome"],
            idade=item["idade"],
            cidade=item["cidade"],
            interesses=item["interesses"],
            seguidores=item["seguidores"],
            premium=item["premium"]
        )

        crud.inserir_usuario(usuario.to_dict())

    # ==========================================
    # READ
    # ==========================================

    print("\n========== READ ==========\n")

    crud.listar_usuarios()

    # ==========================================
    # BUSCAS
    # ==========================================

    print("\n========== BUSCAS ==========\n")

    # Busca por nome
    crud.buscar_usuario_por_nome("Caio")

    # Busca por seguidores
    crud.buscar_por_seguidores(3000)

    # Busca por interesse
    crud.buscar_por_interesse("Games")

    # ==========================================
    # UPDATE
    # ==========================================

    print("\n========== UPDATE ==========\n")

    crud.atualizar_usuario(
        nome="Caio",
        seguidores=5000
    )

    crud.buscar_usuario_por_nome("Caio")

    # ==========================================
    # DELETE
    # ==========================================

    print("\n========== DELETE ==========\n")

    crud.remover_usuario("Maria")

    # ==========================================
    # READ FINAL
    # ==========================================

    print("\n========== ESTADO FINAL ==========\n")

    crud.listar_usuarios()


# ==========================================
# EXECUÇÃO
# ==========================================

if __name__ == "__main__":
    main()