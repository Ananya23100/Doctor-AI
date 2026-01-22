from backend.mcp.tools import (
    check_availability_tool,
    book_appointment_tool
)

MCP_TOOLS = {
    "check_availability": {
        "handler": check_availability_tool
    },
    "book_appointment": {
        "handler": book_appointment_tool
    }
}
