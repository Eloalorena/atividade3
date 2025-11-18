import mysql.connector
from mysql.connector import Error

def conectar():
    try:
        dbconfig = {
            'host': '127.0.0.1',
            'user': 'senai',
            'password': '1234',
            'database': 'empresay',
        }

        con = mysql.connector.connect(**dbconfig)
        return con
    except(Exception, Error) as error:
        print('Não conectou!' + str(error))

def read(con):
        cursor = con.cursor()

        query = '''SELECT * FROM funcionario;'''

        try:
                cursor.execute(query)

                print('\n\t\t\t ** LISTA DE FUNCIONARIOS DA EMPRESA-Y ** ')
                print('\t -- CPF -- \t\t ---------- Nome ---------- \t\t ---------- CARGO ----------')
                for campo in cursor.fetchall():
                    print(f'\t{campo[0]} \t \t\t {campo[1]}')

        except(Exception, Error) as error:
            print('Conectou mas não funcionou ' +str(error))
        finally:
            if con is not None:
                cursor.close()
                con.close()
                print('\n\n Conexão Fechada \n')

def create(con, funcionario):
    cursor = con.cursor()

    query = '''INSERT INTO funcionario(cpf, nome, cargo) VALUES(%s, %s, %s);'''

    try:
        cursor.executemany(query, funcionario)
        con.commit()
    except(Exception, Error) as error:
        print('Conectou mas não funcionou ' + str(error))
    finally:
        if con is not None:
            cursor.close()
            con.close()
            print('\n\n Conexão fechada \n')

def update(con, funcionario):
    cursor = con.cursor()

    query = '''UPDATE funcionario SET nome = %s WHERE cpf = %s; '''

    try:
        cursor.executemany(query, funcionario)
        con.commit()
    except(Exception, Error) as error:
        print('Conectou mas não funcionou ' + str(error))
    finally:
        if con is not None:
            cursor.close()
            con.close()
            print('\n\n Conexão fechada \n')

def delete(con, funcionario):
    cursor = con.cursor()

    query = '''DELETE FROM funcionario WHERE cpf = %s;'''

    try:
        cursor.executemany(query, funcionario)
        con.commit()
    except(Exception, Error) as error:
        print('Conectou mas não funcionou ' + str(error))
    finally:
        if con is not None:
            cursor.close()
            con.close()
            print('\n\n Conexão fechada \n')

# Teste
create(conectar(),[('12345678910', 'Pedro', 'Estagiário'),])
