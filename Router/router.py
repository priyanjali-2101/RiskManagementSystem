from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import Crud.crud as crud
import Schema.schema as schemas
from Database.database import get_db
from Auth.auth_bearer import JWTBearer

router = APIRouter(prefix="/risks", tags=["Risks"])

@router.post("/", response_model=schemas.RiskOut)
def create_risk(risk: schemas.RiskCreate, db: Session = Depends(get_db)):
    return crud.create_risk(db, risk)

@router.get("/", response_model=list[schemas.RiskOut])
def get_risks(db: Session = Depends(get_db)):
    return crud.get_risks(db)

@router.get("/{risk_id}", response_model=schemas.RiskOut)
def get_risk(risk_id: int, db: Session = Depends(get_db)):
    return crud.get_risk(db, risk_id)

@router.put("/{risk_id}", response_model=schemas.RiskOut)
def update_risk(risk_id: int, risk: schemas.RiskUpdate, db: Session = Depends(get_db)):
    return crud.update_risk(db, risk_id, risk)

@router.delete("/{risk_id}", response_model=schemas.RiskOut)
def delete_risk(risk_id: int, db: Session = Depends(get_db)):
    return crud.delete_risk(db, risk_id)

@router.get("/protected", dependencies=[Depends(JWTBearer())])
def protected_route():
    return {"message": "Protected Route"}