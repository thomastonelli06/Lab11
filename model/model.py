import networkx as nx
from database.dao import DAO
from model.tratta import Tratta


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.dao = DAO()
        self._stazioni_raggiungibili = []





    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        self.dao.get_stazioni()
        self.dao.get_collegamenti(year)

        collegamenti = self.dao.list_collegamenti

        for tratta in collegamenti:
            self.G.add_edge(tratta.id_stazione1, tratta.id_stazione2)




    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return self.G.nodes


    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)


    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        #metodo con bfs
        '''
        staz_raggiungibili = []
        albero = nx.bfs_tree(self.G, start)
        for nodo in albero.nodes:  #faccio questo per togliere il la stazione start di partenza dal grafo bfs
            if nodo != start:
                staz_raggiungibili.append(nodo)
        return staz_raggiungibili
        '''


        #metodo ricorsivo
        self._stazioni_raggiungibili.clear()
        self.ricorsione_dfs(start)
        return self._stazioni_raggiungibili[1:]



    def ricorsione_dfs(self,start):
        if start in self._stazioni_raggiungibili:
            return
        else:
            self._stazioni_raggiungibili.append(start)
            vicini = nx.neighbors(self.G, start)
            for staz in vicini:
                if staz not in self._stazioni_raggiungibili:
                    self.ricorsione_dfs(staz)







