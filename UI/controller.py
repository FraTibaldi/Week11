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
        pass
