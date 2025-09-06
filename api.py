from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, Base, engine
from modelTrim import trim  # classe ORM
from pydantic import BaseModel
from typing import Optional
from typing import List

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependência do banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Schema Pydantic
class TrimCreate(BaseModel):
    makeId: Optional[str] = None
    make: Optional[str] = None
    model: Optional[str] = None
    generation: Optional[str] = None
    series: Optional[str] = None
    trim: Optional[str] = None
    bodyType: Optional[str] = None
    loadHeighMm: Optional[str] = None
    numberOfSeats: Optional[str] = None
    lengthMm: Optional[str] = None
    heightMm: Optional[str] = None
    widthMm: Optional[str] = None
    wheelbaseMm: Optional[str] = None
    frontTrackMM: Optional[str] = None
    rearTrackMM: Optional[str] = None
    curbWeightKg: Optional[str] = None
    wheelSizeR14: Optional[str] = None
    groundClearanceMm: Optional[str] = None
    trailerLoadWithBreaksKg: Optional[str] = None
    payloadKg: Optional[str] = None
    frontTrackMM: Optional[str] = None
    clearanceMm: Optional[str] = None
    fullWeightKg: Optional[str] = None
    frontRearAxelLoadKg: Optional[str] = None
    maxTrunkCapacityL: Optional[str] = None
    cargoCompartmentLengthWidthHeightMm: Optional[str] = None
    cargoVolumeM3: Optional[str] = None
    minimumTrunkCapacityL: Optional[str] = None
    maximumTorqueNM: Optional[str] = None
    injectionType: Optional[str] = None
    overheadCamshaft: Optional[str] = None
    cylinderLayout: Optional[str] = None
    numberOfCylinders: Optional[str] = None
    compressionRatio: Optional[str] = None
    engineType: Optional[str] = None
    valvesPerCylinder: Optional[str] = None
    boostType: Optional[str] = None
    cylinderBoreMM: Optional[str] = None
    strokeCycleMm: Optional[str] = None
    enginePlacement: Optional[str] = None
    turnoverOfMaximumTorqueRpm: Optional[str] = None
    maxPowerKw: Optional[str] = None
    presenceOfIntercooler: Optional[str] = None
    capacityCm3: Optional[str] = None
    engineHp: Optional[str] = None
    engineHpRpm: Optional[str] = None
    driveWheels: Optional[str] = None
    boreStrokeRatio: Optional[str] = None
    numberOfGears: Optional[str] = None
    turningCircle: Optional[str] = None
    transmission: Optional[str] = None
    cityFuelPer100KML: Optional[str] = None
    mixedFuelConsumptionPer100KmL: Optional[str] = None
    highwayFuelPer100KmKL: Optional[str] = None
    rangeKm: Optional[str] = None
    emissionStandards: Optional[str] = None
    fuelTankCapacity: Optional[str] = None
    acceleration0To100KmPerHS: Optional[str] = None
    maxSpeedKmPerH: Optional[str] = None
    co2EmissionsGPerKm: Optional[str] = None
    fuelGrade: Optional[str] = None
    backSuspension: Optional[str] = None
    rearBrakes: Optional[str] = None
    frontBrakes: Optional[str] = None
    frontSuspension: Optional[str] = None
    steeringType: Optional[str] = None
    carClass: Optional[str] = None
    countryOfOrigin: Optional[str] = None
    numberOfDoors: Optional[str] = None
    safetyAssessment: Optional[str] = None
    ratingName: Optional[str] = None
    batteryCapacityKwPerH: Optional[str] = None
    electricRangeKm: Optional[str] = None
    chargingTimeH: Optional[str] = None


    class Config:
        from_attributes = True

# Endpoint correto usando ORM
@app.post("/trims/")
def create_trim(trim_data: TrimCreate, db: Session = Depends(get_db)):
    db_trim = trim(**trim_data.dict())  # <-- usa a classe ORM
    db.add(db_trim)
    db.commit()
    db.refresh(db_trim)
    return db_trim
@app.get("/trims_list/", response_model=List[TrimCreate])
def list_trims(db: Session = Depends(get_db)):
    trims = db.query(trim).all()
    return trims
