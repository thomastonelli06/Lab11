from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    def __init__(self):
        self.dict_stazioni = {}
        self.lista_stazioni = []

        self.dict_collegamenti = {}
        self.list_collegamenti = []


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
        try:
            with cnx.cursor(dictionary=True, buffered=True) as cursor:
                cursor.execute(query)
                for row in cursor:
                    stazione = Stazione(**row)
                    self.lista_stazioni.append(stazione)
                    self.dict_stazioni[stazione.id] = stazione
        finally:
            cnx.close()

        return None



        return None

    def get_collegamenti(self,anno):
        self.dict_collegamenti.clear()
        self.list_collegamenti.clear()
        cnx = DBConnect.get_connection()

        if cnx is None:
            print("non connesso")
            return None

        query = '''SELECT id, id_stazione1, id_stazione2, distanza, tipo, durata, anno 
                   FROM tratta 
                   WHERE anno <= %s'''
        try:
            with cnx.cursor(dictionary=True, buffered=True) as cursor:
                cursor.execute(query, (anno,))
                for row in cursor:
                    staz1 = self.dict_stazioni[row["id_stazione1"]]  #recupero oggetti stazione
                    staz2 = self.dict_stazioni[row["id_stazione2"]]
                    tratta = Tratta(row['id'], staz1,staz2, row['distanza'], row['tipo'], row['durata'], row['anno'])
                    self.dict_collegamenti[row["id"]] = tratta
                    self.list_collegamenti.append(tratta)
        finally:
            cnx.close()

        return None







            









