from datetime import datetime
from domain.figurinha_domain import Figurinha


TIPOS_VALIDOS = [
    "comum",
    "brilhante",
    "legends_ouro",
    "legends_bronze"
]


class FigurinhaService:

    def __init__(self, repository):
        self.repository = repository


    def create(self, data):

        self.validate(data)

        now = datetime.now().isoformat()

        figurinha = Figurinha(
            numero=data["numero"],
            tipo=data["tipo"],
            posicao=data["posicao"],
            created_at=now,
            updated_at=now
        )

        self.repository.create(figurinha)

        return figurinha


    def validate(self, data):

        if not data.get("numero"):
            raise ValueError(
                "numero é obrigatório"
            )

        if not data.get("tipo"):
            raise ValueError(
                "tipo é obrigatório"
            )

        if not data.get("posicao"):
            raise ValueError(
                "posicao é obrigatória"
            )

        if data["tipo"] not in TIPOS_VALIDOS:
            raise ValueError(
                "tipo inválido"
            )
        
    def get_all(self):
        
        return self.repository.get_all()
    
    def get_by_id(self, id):

        figurinha = self.repository.get_by_id(id)

        if figurinha is None:
            raise ValueError(
                "figurinha não encontrada"
            ) 
        
        return figurinha
    
    def update(self, id, data):

        figurinha_existente = self.repository.get_by_id(id)

        if figurinha_existente is None:
            raise ValueError(
              "figurinha não encontrada"
            )

        self.validate(data)

        figurinha = Figurinha(
            numero=data["numero"],
            tipo=data["tipo"],
            posicao=data["posicao"],
            id=id,
            created_at=figurinha_existente["created_at"],
            updated_at=datetime.now().isoformat()
        )

        self.repository.update(id, figurinha)

        return figurinha
    
    def delete(self, id):

        figurinha = self.repository.get_by_id(id)

        if figurinha is None:
            raise ValueError(
                "figurinha não encontrada"
            ) 
        
        self.repository.delete(id)
        