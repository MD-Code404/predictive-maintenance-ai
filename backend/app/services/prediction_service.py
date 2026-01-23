import numpy as np
from typing import Dict, List, Optional
from datetime import datetime, timedelta

from ..models.schemas import PredictionResult, MachineStatus, AlertLevel


class PredictionService:
    
    def __init__(self):
        self.sensor_history: Dict[str, List[List[float]]] = {}
        self.prediction_cache: Dict[str, PredictionResult] = {}
        self.sequence_length = 50
    
    def update_history(self, status: MachineStatus):
        machine_id = status.machine_id
        
        if machine_id not in self.sensor_history:
            self.sensor_history[machine_id] = []
        
        sensor_values = [reading.value for reading in status.sensors]
        self.sensor_history[machine_id].append(sensor_values)
        
        if len(self.sensor_history[machine_id]) > 200:
            self.sensor_history[machine_id] = self.sensor_history[machine_id][-150:]
    
    def predict_rul(self, status: MachineStatus) -> PredictionResult:
        self.update_history(status)
        
        machine_id = status.machine_id
        history = self.sensor_history.get(machine_id, [])
        
        if len(history) < 10:
            return self._default_prediction(machine_id, status.rul_hours or 500)
        
        recent = history[-30:] if len(history) >= 30 else history
        recent_array = np.array(recent)
        
        trends = []
        for i in range(recent_array.shape[1]):
            if len(recent_array) > 1:
                sensor_data = recent_array[:, i]
                trend = (sensor_data[-1] - sensor_data[0]) / len(sensor_data)
                trends.append(trend)
            else:
                trends.append(0)
        
        avg_trend = np.mean(np.abs(trends))
        
        base_rul = status.rul_hours or 500
        trend_impact = avg_trend * 100
        predicted_rul = max(0, base_rul - trend_impact)
        
        variance = np.var(recent_array) if len(recent_array) > 1 else 0
        confidence = max(0.5, min(0.95, 0.9 - (variance * 0.01)))
        
        failure_prob = status.failure_probability or 0.1
        if avg_trend > 0.5:
            failure_prob = min(0.99, failure_prob + 0.2)
        
        trend_direction = "degrading" if avg_trend > 0.1 else "stable" if avg_trend > -0.1 else "improving"
        
        if failure_prob > 0.7:
            action = "IMMEDIATE maintenance required"
        elif failure_prob > 0.4:
            action = "Schedule maintenance within 48 hours"
        elif trend_direction == "degrading":
            action = "Monitor closely, plan maintenance"
        else:
            action = "Normal operation, routine checks"
        
        prediction = PredictionResult(
            machine_id=machine_id,
            rul_hours=round(predicted_rul, 1),
            confidence=round(confidence, 2),
            failure_probability=round(failure_prob, 2),
            trend=trend_direction,
            recommended_action=action
        )
        
        self.prediction_cache[machine_id] = prediction
        return prediction
    
    def _default_prediction(self, machine_id: str, base_rul: float) -> PredictionResult:
        return PredictionResult(
            machine_id=machine_id,
            rul_hours=base_rul,
            confidence=0.6,
            failure_probability=0.1,
            trend="stable",
            recommended_action="Collecting data, continue monitoring"
        )
    
    def get_all_predictions(self) -> Dict[str, PredictionResult]:
        return self.prediction_cache
    
    def get_high_risk_machines(self, threshold: float = 0.5) -> List[PredictionResult]:
        return [
            pred for pred in self.prediction_cache.values()
            if pred.failure_probability >= threshold
        ]


prediction_service = PredictionService()
