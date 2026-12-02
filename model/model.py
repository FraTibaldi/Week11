from database.DAO import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._lista_autori = []
        self._dizionario_autori = {}

        self._grafo = None

    def createGraph(self):
        if len(self._lista_autori) == 0:
            self._lista_autori = DAO.read_all_authors()
            for author in self._lista_autori:
                self._dizionario_autori[author.author_id] = author
        # posso iniziare a costruire il grafo o restituire il grafo se già costruito
        if self._grafo is not None:
            return self._grafo
        self._grafo = nx.Graph()
        self._grafo.add_nodes_from(self._lista_autori)
        # aggiungo fìgli archi
        collaborations = DAO.read_all_collaborations(self._dizionario_autori)
        for c in collaborations:
            self._grafo.add_edge(c.a1, c.a2, p = c.p)

        return self._grafo

    def get_top_collaborations(self):
        collaborations = DAO.read_all_collaborations(self._dizionario_autori)
        ordered_collaborations = sorted(collaborations, key = lambda c: c.p, reverse = True)
        top = []
        for i in range(0, 20):
            top.append(ordered_collaborations[i])
        return top

    def createGraphWithSimpleSQL(self):
        if len(self._lista_autori) == 0:
            self._lista_autori = DAO.read_all_authors()
            for author in self._lista_autori:
                self._dizionario_autori[author.author_id] = author
        # posso iniziare a costruire il grafo o restituire il grafo se già costruito
        if self._grafo is not None:
            return self._grafo
        self._grafo = nx.Graph()
        self._grafo.add_nodes_from(self._lista_autori)
        # aggiungo gli archi:
        authorships = DAO.read_all_authorships()
        author_by_publication = {}
        for row in authorships:
            publication_id = row['publication_id']
            author_id = row['author_id']
            if publication_id not in author_by_publication:
                author_by_publication[publication_id] = []
            author_by_publication[publication_id].append(self._dizionario_autori[author_id])

        for coauthors in author_by_publication.values():
            for i in range(0, len(coauthors)):
                for j in range(0, len(coauthors)):
                    a1 = coauthors[i]
                    a2 = coauthors[j]
                    if self._grafo.has_edge(a1, a2):
                        pass
                    else:
                        self._grafo.add_edge(a1, a2, p = 1)

        return self._grafo
