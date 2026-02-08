from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class MarketPrice(Base):
    """
    Market price data for crops to support:
    - Price discovery
    - Best market suggestion
    - Demand forecasting
    """

    __tablename__ = "market_prices"

    id = Column(Integer, primary_key=True, index=True)

    crop_name = Column(String, index=True, nullable=False)
    market_name = Column(String, nullable=True)
    region = Column(String, nullable=True)

    price_per_quintal = Column(Float, nullable=False)
    currency = Column(String, default="INR")

    demand_index = Column(Float, nullable=True)  # AI-generated
    supply_index = Column(Float, nullable=True)

    source = Column(String, nullable=True)  # govt api, mandi, manual

    recorded_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return (
            f"<MarketPrice crop={self.crop_name} "
            f"price={self.price_per_quintal} {self.currency}>"
        )
