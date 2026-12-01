from database.DB_connect import DBConnect
from model.stazione import Stazione


class DAO:
    def __init__(self):
        self.dict_stazioni = {}
        self.lista_stazioni = []

        self.dict_collegamenti = {}


    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO



    def get_stazioni(self):
        cnx = DBConnect.get_connection()

        if cnx is None:
            print("non connesso")
            return None

        query = '''SELECT * FROM stazione'''
        cursor = cnx.cursor(dictionary=True)
        cursor.execute(query)
        for row in cursor:
            stazione = Stazione(**row)
            self.lista_stazioni.append(stazione)
            self.dict_stazioni[stazione.id] = stazione

        return None



        return None

    def get_collegamenti(self,anno):

        cnx = DBConnect.get_connection()

        if cnx is None:
            print("non connesso")
            return None

        query = '''SELECT t.id, t.id_stazione1, t.id_stazione2 
                   FROM tratta t 
                   WHERE stazione.anno <= %s'''
        cursor = cnx.cursor(dictionary=True)
        cursor.execute(query, anno,)
        for row in cursor:
            staz1 = self.dict_stazioni['id_stazione1']  #recupero oggetti stazione
            staz2 = self.dict_stazioni['id_stazione2']









            









