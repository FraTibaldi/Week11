import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handleCreateGraph(self, e):
        grafo = self._model.createGraph()

        self._view._lst_result.controls.clear()
        self._view._lst_result.controls.append(ft.Text(f"{self._model._grafo}"))

        top = self._model.get_top_collaborations()
        for collab in top:
            self._view._lst_result.controls.append(ft.Text(f"{collab}"))

        self._view.update_page()

    def handleConnectedComponent(self, e):
        testo = self._view._txtAuthorId.value
        try:
            id_autore = int(testo)
        except:
            self._view.alert(f"Devi inserire un intero")
            return
        if id_autore not in self._model._dizionario_autori:
            self._view.alert(f"Devi inserire un id valido")
            return
        nodo_sorgente = self._model._dizionario_autori[id_autore]
        """
        albero = self._model.calcolaComponenteConnessa(nodo_sorgente)
        print(albero.nodes)
        """
        lista = self._model.visita_in_profondita_ricorsiva(self, nodo_sorgente)
