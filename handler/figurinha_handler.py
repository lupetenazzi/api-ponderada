from flask import Blueprint
from flask import request
from flask import jsonify
from repository.figurinha_repository import FigurinhaRepository
from service.figurinha_service import FigurinhaService

figurinha_bp = Blueprint(
    "figurinha",
    __name__
)

repository = FigurinhaRepository()

service = FigurinhaService(
    repository
)

@figurinha_bp.route(
    "/figurinha",
    methods=["POST"]
)

def create_figurinha():

    try:

        data = request.get_json()

        figurinha = service.create(data)

        return jsonify({
            "numero": figurinha.numero,
            "tipo": figurinha.tipo,
            "posicao": figurinha.posicao,
            "created_at": figurinha.created_at,
            "updated_at": figurinha.updated_at
        }), 201

    except ValueError as error:

        return jsonify({
            "error": str(error)
        }), 400
    


@figurinha_bp.route(
    "/figurinha",
    methods=["GET"]
)

def get_all_figurinhas():

    figurinhas = service.get_all()

    resultado = []

    for figurinha in figurinhas:

        resultado.append({
            "id": figurinha["id"],
            "numero": figurinha["numero"],
            "tipo": figurinha["tipo"],
            "posicao": figurinha["posicao"],
            "created_at": figurinha["created_at"],
            "updated_at": figurinha["updated_at"]
        })

    return jsonify(resultado), 200



@figurinha_bp.route(
    "/figurinha/<int:id>",
    methods=["GET"]
)
 
def get_figurinha_by_id(id):

    try:

        figurinha = service.get_by_id(id)

        return jsonify({
            "id": figurinha["id"],
            "numero": figurinha["numero"],
            "tipo": figurinha["tipo"],
            "posicao": figurinha["posicao"],
            "created_at": figurinha["created_at"],
            "updated_at": figurinha["updated_at"]
        }), 200

    except ValueError as error:

        return jsonify({
            "error": str(error)
        }), 404
    
@figurinha_bp.route(
    "/figurinha/<int:id>",
    methods=["PUT"]
)

def update_figurinha(id):

    try:

        data = request.get_json()

        figurinha = service.update(
            id,
            data
        )

        return jsonify({
            "id": figurinha.id,
            "numero": figurinha.numero,
            "tipo": figurinha.tipo,
            "posicao": figurinha.posicao,
            "created_at": figurinha.created_at,
            "updated_at": figurinha.updated_at
        }), 200

    except ValueError as error:

        mensagem = str(error)

        if mensagem == "figurinha não encontrada":
            return jsonify({
                "error": mensagem
            }), 404

        return jsonify({
            "error": mensagem
        }), 400
    

@figurinha_bp.route(
    "/figurinha/<int:id>",
    methods=["DELETE"]
)  

def delete_figurinha(id):

    try:

        service.delete(id)

        return "", 204

    except ValueError as error:

        return jsonify({
            "error": str(error)
        }), 404