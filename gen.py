import requests
import sqlite3
import mysql
import connect_to_db
import logging
logging.basicConfig(level=logging.DEBUG,
                    format="%(asctime)s - %(levelname)s - %(message)s",
                    datefmt="%Y-%m-%d %H:%M:%S")
#data retorna uma lista de dicionários, cada dicionário tem 2 chaves e 2 valores
#loop pegando todos e adicionando no banco de dados
conexao = mysql.connector.connect (
    host = 'localhost',
    user = 'root',
    password = 'Embraerboeing1@',
    database = 'cars_db',
    auth_plugin='mysql_native_password'
    )  
cursor = conexao.cursor(dictionary=True)

cursor.execute('select * from model')
model_list = cursor.fetchall()

for model in model_list:
    model_id = model['modelId']
    url = f"https://car-specs.p.rapidapi.com/v2/cars/models/{model_id}/generations"

    headers = {
	"x-rapidapi-key": "e824ddad44msh1ae9f6fafaa3401p13de67jsn2b07211e252c",
	"x-rapidapi-host": "car-specs.p.rapidapi.com"
    }
    response = requests.get(url, headers=headers)
    data = response.json()
    for item in data:
        yearTo = item.get('yearTo')
        yearFrom = item.get('yearFrom')
        cursor.execute('INSERT INTO gen ( idgen, makeName, name, yearFrom, yearTo) VALUES (%s, %s, %s, %s, %s)',
           (item['id'], model['makeName'], item['name'], yearFrom , yearTo ) )
        logging.debug(f'Item: {item['id']} \n make: {model['makeName']}\n, yearFrom: {yearFrom}, yearTo: {yearTo} ')
conexao.commit()
conexao.close()