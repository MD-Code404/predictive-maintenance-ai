"""
Configuration settings for the PredictiveMaint AI backend.
All sensitive values come from environment variables.
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # App Settings
    APP_NAME: str = "PredictiveMaint AI"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Server Settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./data/predictive_maint.db"
    
    # CORS - Frontend URLs allowed to connect
    CORS_ORIGINS: list = ["http://localhost:5173", "http://localhost:3000"]
    
    # Email Settings (Resend) - Optional, for alert notifications
    RESEND_API_KEY: Optional[str] = None
    ALERT_EMAIL_TO: Optional[str] = None
    ALERT_EMAIL_FROM: str = "alerts@predictivemaint.ai"
    
    # Sensor Simulation Settings
    SIMULATION_INTERVAL_SECONDS: float = 1.0  # How often to generate new data
    NUM_MACHINES: int = 5  # Number of machines to simulate
    
    # Alert Thresholds (can be customized per industry)
    ALERT_THRESHOLDS: dict = {
        "temperature": {"warning": 85, "critical": 95},  # Celsius
        "vibration": {"warning": 4.0, "critical": 7.0},  # mm/s
        "pressure": {"warning": 55, "critical": 65},  # PSI
        "rotation_speed": {"warning": 1700, "critical": 1900},  # RPM
        "gas_concentration": {"warning": 100, "critical": 500},  # ppm
        "power_consumption": {"warning": 16, "critical": 19},  # kW
        "acoustic_level": {"warning": 80, "critical": 90},  # dB
        "oil_quality": {"warning": 60, "critical": 40},  # % (lower is worse)
        "flow_rate": {"warning": 8, "critical": 5},  # L/min (lower is worse)
        "humidity": {"warning": 70, "critical": 85},  # %RH
    }
    
    class Config:
        env_file = ".env"
        extra = "allow"


settings = Settings()
