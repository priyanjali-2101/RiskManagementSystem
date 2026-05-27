from sqlalchemy.orm import Session
from Model.models import Risk
from Schema.schema import RiskCreate, RiskUpdate

# Create
def create_risk(db: Session, risk: RiskCreate):
    new_risk = Risk(**risk.dict())
    db.add(new_risk)
    db.commit()
    db.refresh(new_risk)
    return new_risk

# Read all
def get_risks(db: Session):
    return db.query(Risk).all()

# Read one
def get_risk(db: Session, risk_id: int):
    return db.query(Risk).filter(Risk.id == risk_id).first()

# Update
def update_risk(db: Session, risk_id: int, risk: RiskUpdate):
    db_risk = get_risk(db, risk_id)
    if db_risk:
        for key, value in risk.dict(exclude_unset=True).items():
            setattr(db_risk, key, value)
        db.commit()
        db.refresh(db_risk)
    return db_risk

# Delete
def delete_risk(db: Session, risk_id: int):
    db_risk = get_risk(db, risk_id)
    if db_risk:
        db.delete(db_risk)
        db.commit()
    return db_risk
