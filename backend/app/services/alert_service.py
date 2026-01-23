from datetime import datetime
from typing import List, Dict, Optional
import uuid

from ..models.schemas import Alert, AlertLevel, SensorType, MachineStatus, SensorReading
from ..config import settings


class AlertService:
    
    def __init__(self):
        self.active_alerts: Dict[str, Alert] = {}
        self.alert_history: List[Alert] = []
    
    def check_sensor_alert(
        self, 
        machine_id: str, 
        machine_name: str, 
        reading: SensorReading
    ) -> Optional[Alert]:
        
        if reading.alert_level == AlertLevel.NORMAL:
            alert_key = f"{machine_id}_{reading.sensor_type.value}"
            if alert_key in self.active_alerts:
                del self.active_alerts[alert_key]
            return None
        
        thresholds = settings.ALERT_THRESHOLDS.get(reading.sensor_type.value, {})
        threshold = thresholds.get(
            "critical" if reading.alert_level == AlertLevel.CRITICAL else "warning",
            0
        )
        
        message = self._generate_alert_message(
            machine_name, 
            reading.sensor_type, 
            reading.value, 
            reading.unit,
            reading.alert_level
        )
        
        alert = Alert(
            id=str(uuid.uuid4()),
            machine_id=machine_id,
            machine_name=machine_name,
            sensor_type=reading.sensor_type,
            alert_level=reading.alert_level,
            message=message,
            value=reading.value,
            threshold=threshold,
            timestamp=datetime.utcnow(),
            acknowledged=False
        )
        
        alert_key = f"{machine_id}_{reading.sensor_type.value}"
        self.active_alerts[alert_key] = alert
        self.alert_history.append(alert)
        
        if len(self.alert_history) > 1000:
            self.alert_history = self.alert_history[-500:]
        
        return alert
    
    def _generate_alert_message(
        self,
        machine_name: str,
        sensor_type: SensorType,
        value: float,
        unit: str,
        alert_level: AlertLevel
    ) -> str:
        
        severity = "CRITICAL" if alert_level == AlertLevel.CRITICAL else "WARNING"
        
        sensor_messages = {
            SensorType.TEMPERATURE: f"High temperature detected: {value}{unit}",
            SensorType.VIBRATION: f"Excessive vibration: {value}{unit} - possible bearing failure",
            SensorType.PRESSURE: f"Abnormal pressure: {value}{unit} - check for leaks",
            SensorType.ROTATION_SPEED: f"Abnormal rotation speed: {value}{unit}",
            SensorType.GAS_CONCENTRATION: f"GAS LEAK DETECTED: {value}{unit} - EVACUATE AREA",
            SensorType.POWER_CONSUMPTION: f"Power surge: {value}{unit}",
            SensorType.ACOUSTIC_LEVEL: f"Unusual noise level: {value}{unit}",
            SensorType.OIL_QUALITY: f"Oil degradation: {value}{unit} - maintenance needed",
            SensorType.FLOW_RATE: f"Low flow rate: {value}{unit} - possible blockage",
            SensorType.HUMIDITY: f"High humidity: {value}{unit}",
        }
        
        base_message = sensor_messages.get(
            sensor_type, 
            f"Sensor anomaly: {value}{unit}"
        )
        
        return f"[{severity}] {machine_name}: {base_message}"
    
    def process_machine_status(self, status: MachineStatus) -> List[Alert]:
        new_alerts = []
        
        for reading in status.sensors:
            alert = self.check_sensor_alert(
                status.machine_id,
                status.machine_name,
                reading
            )
            if alert:
                new_alerts.append(alert)
        
        return new_alerts
    
    def get_active_alerts(self) -> List[Alert]:
        return list(self.active_alerts.values())
    
    def get_critical_alerts(self) -> List[Alert]:
        return [
            alert for alert in self.active_alerts.values()
            if alert.alert_level == AlertLevel.CRITICAL
        ]
    
    def acknowledge_alert(self, alert_id: str) -> bool:
        for key, alert in self.active_alerts.items():
            if alert.id == alert_id:
                alert.acknowledged = True
                return True
        return False
    
    def get_alert_counts(self) -> Dict[str, int]:
        counts = {"warning": 0, "critical": 0, "emergency": 0}
        for alert in self.active_alerts.values():
            if alert.alert_level.value in counts:
                counts[alert.alert_level.value] += 1
        return counts


alert_service = AlertService()
