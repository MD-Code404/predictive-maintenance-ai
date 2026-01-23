from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Enum as SQLEnum, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from datetime import datetime
import enum

Base = declarative_base()


class AlertLevelDB(enum.Enum):
    NORMAL = "normal"
    WARNING = "warning"
    CRITICAL = "critical"
    EMERGENCY = "emergency"


class SensorReadingDB(Base):
    __tablename__ = "sensor_readings"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    machine_id = Column(String(50), nullable=False, index=True)
    sensor_type = Column(String(50), nullable=False)
    value = Column(Float, nullable=False)
    unit = Column(String(20), nullable=False)
    alert_level = Column(String(20), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)


class AlertDB(Base):
    __tablename__ = "alerts"
    
    id = Column(String(50), primary_key=True)
    machine_id = Column(String(50), nullable=False, index=True)
    machine_name = Column(String(100), nullable=False)
    sensor_type = Column(String(50), nullable=False)
    alert_level = Column(String(20), nullable=False)
    message = Column(String(500), nullable=False)
    value = Column(Float, nullable=False)
    threshold = Column(Float, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    acknowledged = Column(Boolean, default=False)


class MachineDB(Base):
    __tablename__ = "machines"
    
    id = Column(String(50), primary_key=True)
    name = Column(String(100), nullable=False)
    machine_type = Column(String(100), nullable=False)
    location = Column(String(200))
    last_maintenance = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)


class PredictionDB(Base):
    __tablename__ = "predictions"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    machine_id = Column(String(50), nullable=False, index=True)
    rul_hours = Column(Float, nullable=False)
    confidence = Column(Float, nullable=False)
    failure_probability = Column(Float, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)


async def init_db(database_url: str):
    engine = create_async_engine(database_url, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    return engine


def get_async_session(engine):
    return sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
