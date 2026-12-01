from database.DB_connect import DBConnect
from model.stazione import Stazione


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO


    @staticmethod
    def get_stazioni():
        cnx = DBConnect().get_connection()
        result = {}
        if cnx is None:
            print("non connesso")

        query = '''SELECT * FROM stazioni '''
        cursor = cnx.cursor(dictionary=True)
        cursor.execute(query)
        for row in cursor:
            stazione = Stazione(**row)
            result[stazione.id] = stazione

        print(result)
        return result




            









