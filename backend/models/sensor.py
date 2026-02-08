from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class SensorData(Base):
    """
    Time-series IoT sensor data for TimescaleDB
    Supports soil moisture, temperature, humidity, water level, etc.
    """

    __tablename__ = "sensor_data"

    id = Column(Integer, primary_key=True, index=True)

    farm_id = Column(Integer, ForeignKey("farms.id"), nullable=False)

    soil_moisture = Column(Float, nullable=True)
    soil_temperature = Column(Float, nullable=True)
    air_temperature = Column(Float, nullable=True)
    humidity = Column(Float, nullable=True)

    rainfall_mm = Column(Float, nullable=True)
    water_level_cm = Column(Float, nullable=True)

    battery_voltage = Column(Float, nullable=True)

    timestamp = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        index=True
    )

    def __repr__(self):
        return (
            f"<SensorData farm_id={self.farm_id} "
            f"moisture={self.soil_moisture} temp={self.air_temperature}>"
        )
