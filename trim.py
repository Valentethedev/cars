import requests
import sqlite3
import mysql
import connect_to_db

#data retorna uma lista de dicionários, cada dicionário tem 2 chaves e 2 valores
#loop pegando todos e adicionando no banco de dados
conexao = mysql.connector.connect (
    host = 'localhost',
    user = 'root',
    password = 'Embraerboeing1@',
    database = 'cars_db',
    auth_plugin='mysql_native_password'
    )  
cursor = conexao.cursor())
cursor.execute("select * from trimbygen")
trimid_list = cursor.fetch_alll()
for trim in trimid_list:
    trimid = trim[7]
    url = f"https://car-specs.p.rapidapi.com/v2/cars/trims/{trimid}"
    headers = {
	"x-rapidapi-key": "e824ddad44msh1ae9f6fafaa3401p13de67jsn2b07211e252c",
	"x-rapidapi-host": "car-specs.p.rapidapi.com"
    }
    response = requests.get(url, headers=headers)
    data = response.json()
    
    for item in data:
        cursor.execute('INSERT INTO trim (id, makeId, make, model, generation, series, trim, bodyType, loadHeighMm, numberOfSeats, lenghtMm heightMm,' \
        'widthMm, whellbaseMm, frontTrackMM, rearTrackMM, curbWeightKg, wheelSizeR14, groundClearanceMm, trailerLoadWithBreaksKg, payloadKg, frontTrackWidthMm, clearanceMm,' \
        'fullWeightKg, frontRearAxelLoadKg, maxTrunkCapacityL, cargoCompartmentLengthWidthHeightMm, cargoVolumeM3, minimumTrunkCapacityL, maximumTorqueNM, injectionType,' \
        'overheadCamshaft, cylinderLayout, numberOfCylinders, compressionRatio, engineType, valvesPerCylinder, boostType, cylinderBoreMM, strokeCycleMm, enginePlacement, cylinderBoreAndStrokeCycleMm,' \
        'turnoverOfMaximumTorqueRpm, maxPowerKw, presenceOfIntercooler, capacityCm3, engineHp, engineHpRpm, driveWheels, boreStrokeRatio, numberOfGears, turningCircle,' \
        'transmission, cityFuelPer100KML, mixedFuelConsumptionPer100KmL, highwayFuelPer100KmKL, rangeKm, emissionStandards, fuelTankCapacity, acceleration0To100KmPerHS, maxSpeedKmPerH,' \
        'co2EmissionsGPerKm, fuelGrade, backSuspension, rearBrakes, frontBrakes, frontSuspension, steeringType, carClass, countryOfOrigin, numberOfDoors,' \
        'safetyAssessment, ratingName, batteryCapacityKwPerH, electricRangeKm, chargingTimeH ) VALUES (%s, %s, %s, %s)',
           () )
conexao.commit()
conexao.close()