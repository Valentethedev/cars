import requests
import sqlite3
import mysql
import connect_to_db
import logging
#data retorna uma lista de dicionários, cada dicionário tem 2 chaves e 2 valores
#loop pegando todos e adicionando no banco de dados
logging.basicConfig(level=logging.DEBUG,
                    format="%(asctime)s - %(levelname)s - %(message)s",
                    datefmt="%Y-%m-%d %H:%M:%S")
conexao = mysql.connector.connect (
    host = 'localhost',
    user = 'root',
    password = 'Embraerboeing1@',
    database = 'cars_db',
    auth_plugin='mysql_native_password'
    )  
cursor = conexao.cursor(dictionary=True)

cursor.execute('select * from gen')
gen_list = cursor.fetchall()

for gen in gen_list:
    gen_id = gen['idgen']
    url = f"https://car-specs.p.rapidapi.com/v2/cars/generations/{gen_id}/trims"


    headers = {
	"x-rapidapi-key": "e824ddad44msh1ae9f6fafaa3401p13de67jsn2b07211e252c",
	"x-rapidapi-host": "car-specs.p.rapidapi.com"
    }
    response = requests.get(url, headers=headers)
    data = response.json()
    for item in data:
        cursor.execute("insert into trimbygen (model, genId, gen) values (%s, %s, %s)",(item['series'], item['id'], item['generation']))
        logging.debug(f"Trimid: {item['id']}")
conexao.commit()
conexao.close() 