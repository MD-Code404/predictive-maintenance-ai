import numpy as np
from datetime import datetime
from typing import Dict, List, Optional
import random
import math

from ..models.schemas import SensorReading, SensorType, AlertLevel, MachineStatus
from ..config import settings


class SensorSimulator:
    
    SENSOR_CONFIGS = {
        SensorType.TEMPERATURE: {"unit": "C", "base": 70, "noise": 3, "drift_speed": 0.1},
        SensorType.VIBRATION: {"unit": "mm/s", "base": 2.5, "noise": 0.3, "drift_speed": 0.05},
        SensorType.PRESSURE: {"unit": "PSI", "base": 42, "noise": 2, "drift_speed": 0.08},
        SensorType.ROTATION_SPEED: {"unit": "RPM", "base": 1500, "noise": 20, "drift_speed": 5},
        SensorType.GAS_CONCENTRATION: {"unit": "ppm", "base": 20, "noise": 5, "drift_speed": 2},
        SensorType.POWER_CONSUMPTION: {"unit": "kW", "base": 12, "noise": 0.5, "drift_speed": 0.1},
        SensorType.ACOUSTIC_LEVEL: {"unit": "dB", "base": 68, "noise": 2, "drift_speed": 0.5},
        SensorType.OIL_QUALITY: {"unit": "%", "base": 92, "noise": 1, "drift_speed": -0.05},
        SensorType.FLOW_RATE: {"unit": "L/min", "base": 12, "noise": 0.5, "drift_speed": -0.02},
        SensorType.HUMIDITY: {"unit": "%RH", "base": 45, "noise": 3, "drift_speed": 0.1},
    }
    
    MACHINE_TYPES = [
        "Compressor Unit A",
        "Pump Station B",
        "Turbine Generator C",
        "Heat Exchanger D",
        "Hydraulic Press E",
    ]
    
    def __init__(self, num_machines: int = 5):
        self.num_machines = num_machines
        self.machines: Dict[str, dict] = {}
        self.time_step = 0
        self._initialize_machines()
    
    def _initialize_machines(self):
        for i in range(self.num_machines):
            machine_id = f"MACHINE_{i+1:03d}"
            degradation_rate = random.uniform(0.0001, 0.001)
            failure_cycle = random.randint(500, 2000)
            
            self.machines[machine_id] = {
                "id": machine_id,
                "name": self.MACHINE_TYPES[i % len(self.MACHINE_TYPES)],
                "degradation_rate": degradation_rate,
                "current_degradation": random.uniform(0, 0.3),
                "failure_cycle": failure_cycle,
                "current_cycle": random.randint(0, int(failure_cycle * 0.7)),
                "anomaly_active": False,
                "anomaly_sensor": None,
                "anomaly_start_time": None,
            }
    
    def _trigger_random_anomaly(self, machine_id: str):
        machine = self.machines[machine_id]
        if not machine["anomaly_active"] and random.random() < 0.002:
            machine["anomaly_active"] = True
            machine["anomaly_sensor"] = random.choice(list(SensorType))
            machine["anomaly_start_time"] = self.time_step
    
    def _get_alert_level(self, sensor_type: SensorType, value: float) -> AlertLevel:
        thresholds = settings.ALERT_THRESHOLDS.get(sensor_type.value, {})
        warning = thresholds.get("warning", float("inf"))
        critical = thresholds.get("critical", float("inf"))
        
        is_inverse = sensor_type in [SensorType.OIL_QUALITY, SensorType.FLOW_RATE]
        
        if is_inverse:
            if value <= critical:
                return AlertLevel.CRITICAL
            elif value <= warning:
                return AlertLevel.WARNING
            return AlertLevel.NORMAL
        else:
            if value >= critical:
                return AlertLevel.CRITICAL
            elif value >= warning:
                return AlertLevel.WARNING
            return AlertLevel.NORMAL
    
    def _generate_sensor_value(self, machine_id: str, sensor_type: SensorType) -> float:
        machine = self.machines[machine_id]
        config = self.SENSOR_CONFIGS[sensor_type]
        
        base = config["base"]
        noise = config["noise"]
        drift_speed = config["drift_speed"]
        
        degradation = machine["current_degradation"]
        degradation_factor = 1 + (degradation * 0.5)
        
        time_variation = math.sin(self.time_step * 0.01) * noise * 0.3
        random_noise = np.random.normal(0, noise * 0.5)
        
        value = base * degradation_factor + time_variation + random_noise
        
        if machine["anomaly_active"] and machine["anomaly_sensor"] == sensor_type:
            anomaly_duration = self.time_step - machine["anomaly_start_time"]
            anomaly_factor = min(anomaly_duration * 0.1, 2.0)
            
            if sensor_type in [SensorType.OIL_QUALITY, SensorType.FLOW_RATE]:
                value -= anomaly_factor * config["base"] * 0.1
            else:
                value += anomaly_factor * config["base"] * 0.15
        
        return round(value, 2)
    
    def generate_reading(self, machine_id: str, sensor_type: SensorType) -> SensorReading:
        config = self.SENSOR_CONFIGS[sensor_type]
        value = self._generate_sensor_value(machine_id, sensor_type)
        alert_level = self._get_alert_level(sensor_type, value)
        
        return SensorReading(
            sensor_type=sensor_type,
            value=value,
            unit=config["unit"],
            alert_level=alert_level,
            timestamp=datetime.utcnow()
        )
    
    def generate_machine_status(self, machine_id: str) -> MachineStatus:
        machine = self.machines[machine_id]
        
        self._trigger_random_anomaly(machine_id)
        
        sensors = [
            self.generate_reading(machine_id, sensor_type)
            for sensor_type in SensorType
        ]
        
        alert_levels = [s.alert_level for s in sensors]
        if AlertLevel.CRITICAL in alert_levels:
            overall_status = AlertLevel.CRITICAL
        elif AlertLevel.WARNING in alert_levels:
            overall_status = AlertLevel.WARNING
        else:
            overall_status = AlertLevel.NORMAL
        
        remaining_cycles = machine["failure_cycle"] - machine["current_cycle"]
        rul_hours = max(0, remaining_cycles * 0.5)
        
        machine["current_cycle"] += 1
        machine["current_degradation"] += machine["degradation_rate"]
        
        if machine["current_cycle"] >= machine["failure_cycle"]:
            machine["current_cycle"] = 0
            machine["current_degradation"] = random.uniform(0, 0.1)
            machine["anomaly_active"] = False
        
        return MachineStatus(
            machine_id=machine_id,
            machine_name=machine["name"],
            status=overall_status,
            sensors=sensors,
            rul_hours=round(rul_hours, 1),
            rul_confidence=round(0.85 + random.uniform(-0.1, 0.1), 2),
            failure_probability=round(min(0.99, machine["current_degradation"]), 2),
            last_maintenance=None,
            next_recommended_maintenance=None
        )
    
    def generate_all_machines(self) -> List[MachineStatus]:
        self.time_step += 1
        return [
            self.generate_machine_status(machine_id)
            for machine_id in self.machines
        ]
    
    def inject_anomaly(self, machine_id: str, sensor_type: SensorType):
        if machine_id in self.machines:
            machine = self.machines[machine_id]
            machine["anomaly_active"] = True
            machine["anomaly_sensor"] = sensor_type
            machine["anomaly_start_time"] = self.time_step
    
    def clear_anomaly(self, machine_id: str):
        if machine_id in self.machines:
            self.machines[machine_id]["anomaly_active"] = False
            self.machines[machine_id]["anomaly_sensor"] = None


simulator = SensorSimulator(num_machines=settings.NUM_MACHINES)
