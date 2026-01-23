from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from enum import Enum


class AlertLevel(str, Enum):
    NORMAL = "normal"
    WARNING = "warning"
    CRITICAL = "critical"
    EMERGENCY = "emergency"


class SensorType(str, Enum):
    TEMPERATURE = "temperature"
    VIBRATION = "vibration"
    PRESSURE = "pressure"
    ROTATION_SPEED = "rotation_speed"
    GAS_CONCENTRATION = "gas_concentration"
    POWER_CONSUMPTION = "power_consumption"
    ACOUSTIC_LEVEL = "acoustic_level"
    OIL_QUALITY = "oil_quality"
    FLOW_RATE = "flow_rate"
    HUMIDITY = "humidity"


class SensorReading(BaseModel):
    sensor_type: SensorType
    value: float
    unit: str
    alert_level: AlertLevel
    timestamp: datetime


class MachineStatus(BaseModel):
    machine_id: str
    machine_name: str
    status: AlertLevel
    sensors: List[SensorReading]
    rul_hours: Optional[float] = None
    rul_confidence: Optional[float] = None
    failure_probability: Optional[float] = None
    last_maintenance: Optional[datetime] = None
    next_recommended_maintenance: Optional[datetime] = None


class Alert(BaseModel):
    id: str
    machine_id: str
    machine_name: str
    sensor_type: SensorType
    alert_level: AlertLevel
    message: str
    value: float
    threshold: float
    timestamp: datetime
    acknowledged: bool = False


class PredictionResult(BaseModel):
    machine_id: str
    rul_hours: float
    confidence: float
    failure_probability: float
    trend: str
    recommended_action: str


class DashboardData(BaseModel):
    machines: List[MachineStatus]
    active_alerts: List[Alert]
    total_machines: int
    healthy_count: int
    warning_count: int
    critical_count: int
