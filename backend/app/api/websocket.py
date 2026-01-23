import asyncio
import socketio
from typing import Set

from ..services.sensor_simulator import simulator
from ..services.alert_service import alert_service
from ..services.prediction_service import prediction_service
from ..config import settings

sio = socketio.AsyncServer(
    async_mode='asgi',
    cors_allowed_origins=settings.CORS_ORIGINS
)

connected_clients: Set[str] = set()
broadcast_task = None


@sio.event
async def connect(sid, environ):
    connected_clients.add(sid)
    print(f"Client connected: {sid}")
    await sio.emit('connection_status', {'status': 'connected', 'client_id': sid}, to=sid)


@sio.event
async def disconnect(sid):
    connected_clients.discard(sid)
    print(f"Client disconnected: {sid}")


@sio.event
async def request_data(sid, data=None):
    machines = simulator.generate_all_machines()
    all_alerts = []
    all_predictions = []
    
    for machine in machines:
        alerts = alert_service.process_machine_status(machine)
        all_alerts.extend(alerts)
        prediction = prediction_service.predict_rul(machine)
        all_predictions.append(prediction)
    
    await sio.emit('dashboard_update', {
        'machines': [m.model_dump(mode='json') for m in machines],
        'alerts': [a.model_dump(mode='json') for a in alert_service.get_active_alerts()],
        'predictions': [p.model_dump(mode='json') for p in all_predictions]
    }, to=sid)


@sio.event
async def inject_test_anomaly(sid, data):
    machine_id = data.get('machine_id', 'MACHINE_001')
    sensor_type = data.get('sensor_type', 'temperature')
    
    from ..models.schemas import SensorType
    try:
        sensor = SensorType(sensor_type)
        simulator.inject_anomaly(machine_id, sensor)
        await sio.emit('anomaly_injected', {
            'machine_id': machine_id,
            'sensor_type': sensor_type
        }, to=sid)
    except ValueError:
        await sio.emit('error', {'message': 'Invalid sensor type'}, to=sid)


async def broadcast_updates():
    while True:
        if connected_clients:
            machines = simulator.generate_all_machines()
            new_alerts = []
            predictions = []
            
            for machine in machines:
                alerts = alert_service.process_machine_status(machine)
                new_alerts.extend(alerts)
                pred = prediction_service.predict_rul(machine)
                predictions.append(pred)
            
            critical_alerts = [a for a in new_alerts if a.alert_level.value == 'critical']
            
            await sio.emit('dashboard_update', {
                'machines': [m.model_dump(mode='json') for m in machines],
                'alerts': [a.model_dump(mode='json') for a in alert_service.get_active_alerts()],
                'predictions': [p.model_dump(mode='json') for p in predictions],
                'timestamp': str(asyncio.get_event_loop().time())
            })
            
            for alert in critical_alerts:
                await sio.emit('critical_alert', alert.model_dump(mode='json'))
        
        await asyncio.sleep(settings.SIMULATION_INTERVAL_SECONDS)


def start_broadcast():
    global broadcast_task
    if broadcast_task is None:
        broadcast_task = asyncio.create_task(broadcast_updates())


def stop_broadcast():
    global broadcast_task
    if broadcast_task:
        broadcast_task.cancel()
        broadcast_task = None
