from database.DB_connect import DBConnect
from model.author import Author
from model.collaboration import Collaboration


class DAO:
    @staticmethod
    def read_all_authors():
        connection = DBConnect.get_connection()
        cursor = connection.cursor(dictionary = True)
        query = """SELECT * FROM authors"""
        cursor.execute(query)
        result = []
        for row in cursor:
            a = Author(**row)
            result.append(a)

        return result

    @staticmethod
    def read_all_collaborations(dizionario_autori):
        connection = DBConnect.get_connection()
        cursor = connection.cursor(dictionary = True)
        query = """SELECT a1.author_id AS id1, a2.author_id AS id2, COUNT(*) AS p
                   FROM authorship a1, authorship a2
                   WHERE a1.publication_id = a2.publication_id AND a1.author_id < a2.author_id 
                   GROUP BY id1, id2"""
        cursor.execute(query)
        result = []
        for row in cursor:
            autore1 = dizionario_autori[row['id1']]
            autore2 = dizionario_autori[row['id2']]
            c = Collaboration(autore1, autore2, row['p'])
            result.append(c)

        return result
    # se adesso abbiamo risolto l'esercizio principalmente in SQL (parte difficile era la query),
    # ora proviamo a risolverlo principalmente in python tirando fuori tutte le authorship
    @staticmethod
    def read_all_authorships():
        connection = DBConnect.get_connection()
        cursor = connection.cursor(dictionary=True)
        query = """SELECT publication_id, author_id FROM authorship"""
        cursor.execute(query)
        result = []
        for row in cursor:
            result.append(row)

        return result


