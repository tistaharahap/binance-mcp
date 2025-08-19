
from pydantic import ValidationError

from binance_mcp.client import get_binance_client
from binance_mcp.models import BinanceConnectivityResponse, BinanceServerTimeResponse, DateTimeResponse


def get_current_datetime() -> DateTimeResponse:
    """
    Get the current date and time in ISO8601 format.

    Returns:
        DateTimeResponse: Object containing:
            - datetime_iso: Current date and time in ISO8601 format
            - timestamp: Unix timestamp
            - timezone: Timezone information (UTC)
    """
    return DateTimeResponse()


def binance_server_time() -> BinanceServerTimeResponse:
    client = get_binance_client()
    response = client.get_server_time()

    try:
        return BinanceServerTimeResponse(**response)
    except ValidationError as exc:
        raise ValueError("Invalid response from Binance server time API") from exc


def binance_test_connectivity() -> BinanceConnectivityResponse:
    """
    Test connectivity to the Binance API.

    Returns:
        BinanceConnectivityResponse: Object containing:
            - result: True if connectivity is successful, False otherwise
    """
    client = get_binance_client()
    response = client.ping()

    if response is None:
        return BinanceConnectivityResponse(reachable=False)
    else:
        return BinanceConnectivityResponse(reachable=True)
