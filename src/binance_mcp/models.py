from datetime import UTC, datetime

from pydantic import BaseModel, Field


class DateTimeResponse(BaseModel):
    """Response model for get_current_datetime tool"""

    timestamp: str = Field(
        description="ISO8601 timestamp of now",
        default_factory=lambda: datetime.now(tz=UTC).isoformat(),
    )


class BinanceServerTimeResponse(BaseModel):
    """Response model for binance_server_time tool"""

    server_time: int = Field(
        description="Unix timestamp in milliseconds representing the Binance server time", alias="serverTime"
    )


class BinanceConnectivityResponse(BaseModel):
    """Response model for binance_test_connectivity tool"""

    timestamp: str = Field(
        description="ISO8601 timestamp of the connectivity check",
        default_factory=lambda: datetime.now(tz=UTC).isoformat(),
    )
    reachable: bool = Field(description="Binance API connectivity status")
