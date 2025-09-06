import requests
import sqlite3
import mysql
import connect_to_db
url = "https://car-specs.p.rapidapi.com/v2/cars/makes"

headers = {
	"x-rapidapi-key": "e824ddad44msh1ae9f6fafaa3401p13de67jsn2b07211e252c",
	"x-rapidapi-host": "car-specs.p.rapidapi.com"
}

response = requests.get(url, headers=headers)

data = response.json()
#data retorna uma lista de dicionários, cada dicionário tem 2 chaves e 2 valores
#loop pegando todos e adicionando no banco de dados
conexao = mysql.connector.connect (
    host = 'localhost',
    user = 'root',
    password = 'Embraerboeing1@',
    database = 'cars_db',
    auth_plugin='mysql_native_password'
    )  
cursor = conexao.cursor()
for item in data:
  cursor.execute('INSERT INTO make (makeId, makeName) VALUES (%s, %s)',
           (item['id'], item['name']) )

conexao.commit()
conexao.close()