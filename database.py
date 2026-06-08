from pymongo import MongoClient
from pprint import pprint


class MongoCRUD:

    def __init__(self):
        """
        Conecta ao MongoDB
        """

        self.client = MongoClient(
            "mongodb://localhost:27017/"
        )

        self.db = self.client["rede_social"]

        self.collection = self.db["usuarios"]

        print("✅ MongoDB conectado!\n")

    # ==================================================
    # CREATE
    # ==================================================

    def inserir_usuario(self, usuario):
        """
        Insere um usuário no banco
        """

        resultado = self.collection.insert_one(
            usuario
        )

        print(
            f"✅ Usuário inserido! "
            f"ID: {resultado.inserted_id}"
        )

    # ==================================================
    # READ
    # ==================================================

    def listar_usuarios(self):
        """
        Lista todos os usuários
        """

        usuarios = self.collection.find()

        print("📋 Usuários cadastrados:\n")

        for usuario in usuarios:

            pprint(usuario)

        print()

    # ==================================================
    # BUSCA POR NOME
    # ==================================================

    def buscar_usuario_por_nome(self, nome):
        """
        Busca usuário pelo nome
        """

        usuario = self.collection.find_one(
            {"nome": nome}
        )

        if usuario:

            print("\n🔍 Usuário encontrado:\n")

            pprint(usuario)

            print()

        else:

            print(
                "\n❌ Usuário não encontrado.\n"
            )

    # ==================================================
    # BUSCA POR SEGUIDORES
    # ==================================================

    def buscar_por_seguidores(self, minimo):
        """
        Busca usuários com seguidores
        acima do valor informado
        """

        usuarios = self.collection.find(
            {
                "seguidores": {
                    "$gt": minimo
                }
            }
        )

        print(
            f"\n📈 Usuários com mais de "
            f"{minimo} seguidores:\n"
        )

        encontrou = False

        for usuario in usuarios:

            pprint(usuario)

            encontrou = True

        if not encontrou:

            print(
                "❌ Nenhum usuário encontrado."
            )

        print()

    # ==================================================
    # BUSCA POR INTERESSE
    # ==================================================

    def buscar_por_interesse(self, interesse):
        """
        Busca usuários por interesse
        """

        usuarios = self.collection.find(
            {
                "interesses": interesse
            }
        )

        print(
            f"\n🎮 Usuários interessados em "
            f"{interesse}:\n"
        )

        encontrou = False

        for usuario in usuarios:

            pprint(usuario)

            encontrou = True

        if not encontrou:

            print(
                "❌ Nenhum usuário encontrado."
            )

        print()

    # ==================================================
    # UPDATE
    # ==================================================

    def atualizar_usuario(
        self,
        nome,
        seguidores
    ):
        """
        Atualiza quantidade de seguidores
        """

        resultado = self.collection.update_one(
            {"nome": nome},
            {
                "$set": {
                    "seguidores": seguidores
                }
            }
        )

        if resultado.modified_count > 0:

            print(
                "\n✅ Usuário atualizado "
                "com sucesso!\n"
            )

        else:

            print(
                "\n❌ Usuário não encontrado.\n"
            )

    # ==================================================
    # DELETE
    # ==================================================

    def remover_usuario(self, nome):
        """
        Remove usuário pelo nome
        """

        resultado = self.collection.delete_one(
            {"nome": nome}
        )

        if resultado.deleted_count > 0:

            print(
                "\n🗑️ Usuário removido "
                "com sucesso!\n"
            )

        else:

            print(
                "\n❌ Usuário não encontrado.\n"
            )

    # ==================================================
    # LIMPAR COLLECTION
    # ==================================================

    def limpar_collection(self):
        """
        Remove todos os documentos
        da collection
        """

        self.collection.delete_many({})

        print(
            "⚠️ Collection limpa!\n"
        )