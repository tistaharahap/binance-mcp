from pydantic import ValidationError

from binance_mcp.client import get_binance_client
from binance_mcp.models import BinanceConnectivityResponse, BinanceServerTimeResponse


def spot_server_time() -> BinanceServerTimeResponse:
    client = get_binance_client()
    response = client.get_server_time()

    try:
        return BinanceServerTimeResponse(**response)
    except ValidationError as exc:
        raise ValueError("Invalid response from Binance server time API") from exc


def spot_test_connectivity() -> BinanceConnectivityResponse:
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
