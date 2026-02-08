from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Farm(Base):
    __tablename__ = "farms"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    name = Column(String, nullable=True)
    location = Column(String, nullable=True)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)

    soil_type = Column(String, nullable=True)
    soil_ph = Column(Float, nullable=True)
    soil_organic_carbon = Column(Float, nullable=True)

    irrigation_type = Column(String, nullable=True)  # drip, flood, rainfed
    area_hectares = Column(Float, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f"<Farm id={self.id} user_id={self.user_id} soil={self.soil_type}>"
