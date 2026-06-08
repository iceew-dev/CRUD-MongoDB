class Usuario:

    def __init__(self, nome, idade, cidade,
                 interesses, seguidores, premium):

        self.nome = nome
        self.idade = idade
        self.cidade = cidade
        self.interesses = interesses
        self.seguidores = seguidores
        self.premium = premium

    def to_dict(self):
        """
        Converte objeto para dicionário
        """

        return {
            "nome": self.nome,
            "idade": self.idade,
            "cidade": self.cidade,
            "interesses": self.interesses,
            "seguidores": self.seguidores,
            "premium": self.premium
        }