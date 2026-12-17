from datetime import datetime
from typing import Optional
from sqlalchemy import Column, DateTime, Float, Integer, String
from model.base import Base


class Paciente(Base):
    __tablename__ = "pacientes"

    id = Column("pk_paciente", Integer, primary_key=True)
    name = Column("Name", String(140), nullable=True)
    age = Column("Age", Float, nullable=True)
    sex = Column("Sex", Float, nullable=True)
    cp = Column("ChestPainType", Float, nullable=True)
    trestbps = Column("RestingBP", Float, nullable=True)
    chol = Column("Cholesterol", Float, nullable=True)
    fbs = Column("FastingBS", Float, nullable=True)
    restecg = Column("RestingECG", Float, nullable=True)
    thalach = Column("MaxHR", Float, nullable=True)
    exang = Column("ExerciseAngina", Float, nullable=True)
    oldpeak = Column("Oldpeak", Float, nullable=True)
    slope = Column("STSlope", Float, nullable=True)
    ca = Column("MajorVessels", Float, nullable=True)
    thal = Column("Thalassemia", Float, nullable=True)
    outcome = Column("Diagnostic", Integer, nullable=True)
    data_insercao = Column(DateTime, default=datetime.now, nullable=False)

    def __init__(
        self,
        age: Optional[float] = None,
        sex: Optional[float] = None,
        cp: Optional[float] = None,
        trestbps: Optional[float] = None,
        chol: Optional[float] = None,
        fbs: Optional[float] = None,
        restecg: Optional[float] = None,
        thalach: Optional[float] = None,
        exang: Optional[float] = None,
        oldpeak: Optional[float] = None,
        slope: Optional[float] = None,
        ca: Optional[float] = None,
        thal: Optional[float] = None,
        outcome: Optional[int] = None,
        name: Optional[str] = None,
        data_insercao: Optional[datetime] = None,
    ):
        self.name = name
        self.age = age
        self.sex = sex
        self.cp = cp
        self.trestbps = trestbps
        self.chol = chol
        self.fbs = fbs
        self.restecg = restecg
        self.thalach = thalach
        self.exang = exang
        self.oldpeak = oldpeak
        self.slope = slope
        self.ca = ca
        self.thal = thal
        self.outcome = outcome
        if data_insercao is not None:
            self.data_insercao = data_insercao

    def to_dict(self) -> dict:
        diagnostico = (
            "Risco de doença coronária"
            if self.outcome == 1
            else "Sem indicativo de doença coronária"
        )
        return {
            "id": self.id,
            "name": self.name,
            "previsao": self.outcome,
            "diagnostico_binario": diagnostico,
            "data_insercao": self.data_insercao.isoformat() if self.data_insercao else None,
            "features": {
                "age": self.age,
                "sex": self.sex,
                "cp": self.cp,
                "trestbps": self.trestbps,
                "chol": self.chol,
                "fbs": self.fbs,
                "restecg": self.restecg,
                "thalach": self.thalach,
                "exang": self.exang,
                "oldpeak": self.oldpeak,
                "slope": self.slope,
                "ca": self.ca,
                "thal": self.thal,
            },
        }