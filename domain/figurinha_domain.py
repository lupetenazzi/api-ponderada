class Figurinha:

    def __init__(
        self,
        numero,
        tipo,
        posicao,
        id=None,
        created_at=None,
        updated_at=None
    ):
        self.id = id
        self.numero = numero
        self.tipo = tipo
        self.posicao = posicao
        self.created_at = created_at
        self.updated_at = updated_at