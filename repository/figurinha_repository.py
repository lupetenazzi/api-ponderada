import datetime
from db.db import get_connection
from domain.figurinha_domain import Figurinha


class FigurinhaRepository:

    def create(self, figurinha):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO figurinhas
        (
            numero,
            tipo,
            posicao,
            created_at,
            updated_at
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            figurinha.numero,
            figurinha.tipo,
            figurinha.posicao,
            figurinha.created_at,
            figurinha.updated_at
        ))

        conn.commit()
        conn.close()

    def get_all(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT *
        FROM figurinhas
        """)

        figurinhas = cursor.fetchall()
        conn.close()

        return figurinhas
    
    def get_by_id(self, id):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT *
        FROM figurinhas
        WHERE id = ?
        """,
        (id,))

        figurinha = cursor.fetchone()
        conn.close()

        return figurinha
    
    def update(self, id, figurinha):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE figurinhas
            SET
                numero = ?,
                tipo = ?,
                posicao = ?,
                updated_at = ?
            WHERE id = ?
        """, 
        (
            figurinha.numero,
            figurinha.tipo,
            figurinha.posicao,
            figurinha.updated_at,
            id
        ))

        conn.commit()
        conn.close()

    
    def delete(self, id):
        
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        DELETE FROM figurinhas
        WHERE id = ?
        """,
        (id,))

        conn.commit()
        conn.close()
