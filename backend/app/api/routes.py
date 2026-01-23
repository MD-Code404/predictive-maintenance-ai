from fastapi import APIRouter, HTTPException
from typing import List

from ..models.schemas import MachineStatus, Alert, PredictionResult, DashboardData, AlertLevel
from ..services.sensor_simulator import simulator
from ..services.alert_service import alert_service
from ..services.prediction_service import prediction_service

router = APIRouter()


@router.get("/health")
async def health_check():
    return {"status": "healthy", "service": "PredictiveMaint AI"}


@router.get("/machines", response_model=List[MachineStatus])
async def get_all_machines():
    return simulator.generate_all_machines()


@router.get("/machines/{machine_id}", response_model=MachineStatus)
async def get_machine(machine_id: str):
    if machine_id not in simulator.machines:
        raise HTTPException(status_code=404, detail="Machine not found")
    return simulator.generate_machine_status(machine_id)


@router.get("/alerts", response_model=List[Alert])
async def get_alerts():
    return alert_service.get_active_alerts()


@router.get("/alerts/critical", response_model=List[Alert])
async def get_critical_alerts():
    return alert_service.get_critical_alerts()


@router.post("/alerts/{alert_id}/acknowledge")
async def acknowledge_alert(alert_id: str):
    success = alert_service.acknowledge_alert(alert_id)
    if not success:
        raise HTTPException(status_code=404, detail="Alert not found")
    return {"status": "acknowledged"}


@router.get("/predictions", response_model=List[PredictionResult])
async def get_predictions():
    return list(prediction_service.get_all_predictions().values())


@router.get("/predictions/{machine_id}", response_model=PredictionResult)
async def get_machine_prediction(machine_id: str):
    predictions = prediction_service.get_all_predictions()
    if machine_id not in predictions:
        raise HTTPException(status_code=404, detail="No prediction available")
    return predictions[machine_id]


@router.get("/predictions/high-risk", response_model=List[PredictionResult])
async def get_high_risk_machines(threshold: float = 0.5):
    return prediction_service.get_high_risk_machines(threshold)


@router.get("/dashboard", response_model=DashboardData)
async def get_dashboard_data():
    machines = simulator.generate_all_machines()
    
    for machine in machines:
        alerts = alert_service.process_machine_status(machine)
        prediction_service.predict_rul(machine)
    
    active_alerts = alert_service.get_active_alerts()
    
    healthy = sum(1 for m in machines if m.status == AlertLevel.NORMAL)
    warning = sum(1 for m in machines if m.status == AlertLevel.WARNING)
    critical = sum(1 for m in machines if m.status == AlertLevel.CRITICAL)
    
    return DashboardData(
        machines=machines,
        active_alerts=active_alerts,
        total_machines=len(machines),
        healthy_count=healthy,
        warning_count=warning,
        critical_count=critical
    )


@router.post("/simulate/anomaly/{machine_id}")
async def inject_anomaly(machine_id: str, sensor_type: str):
    from ..models.schemas import SensorType
    try:
        sensor = SensorType(sensor_type)
        simulator.inject_anomaly(machine_id, sensor)
        return {"status": "anomaly_injected", "machine": machine_id, "sensor": sensor_type}
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid sensor type")


@router.post("/simulate/clear/{machine_id}")
async def clear_anomaly(machine_id: str):
    simulator.clear_anomaly(machine_id)
    return {"status": "anomaly_cleared", "machine": machine_id}
