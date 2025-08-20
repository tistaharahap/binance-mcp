from binance_mcp.models import DateTimeResponse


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
