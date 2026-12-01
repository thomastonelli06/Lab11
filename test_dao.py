from database.dao import DAO

DAO().get_stazioni()
print(DAO().dict_stazioni)
