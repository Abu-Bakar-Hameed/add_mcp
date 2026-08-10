
from fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("Civic Services MCP")


# -----------------------------
# TOOL 1: Add two numbers
# -----------------------------
@mcp.tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b


# -----------------------------
# TOOL 2: Get complaint status
# -----------------------------
@mcp.tool
def get_complaint_status(complaint_id: int) -> dict:
    """Get the status of a civic complaint."""

    # Demo data for now
    complaints = {
        1: {
            "id": 1,
            "title": "Broken street light",
            "department": "Electricity",
            "status": "In Progress",
        },
        2: {
            "id": 2,
            "title": "Garbage collection problem",
            "department": "Sanitation",
            "status": "Resolved",
        },
    }

    complaint = complaints.get(complaint_id)

    if not complaint:
        return {
            "success": False,
            "message": "Complaint not found",
        }

    return {
        "success": True,
        "complaint": complaint,
    }


# -----------------------------
# TOOL 3: Create complaint
# -----------------------------
@mcp.tool
def create_complaint(
    title: str,
    description: str,
    department: str,
) -> dict:
    """Create a new civic complaint."""

    return {
        "success": True,
        "message": "Complaint created successfully",
        "complaint": {
            "title": title,
            "description": description,
            "department": department,
            "status": "Submitted",
        },
    }


# -----------------------------
# Run MCP server
# -----------------------------
if __name__ == "__main__":
    mcp.run()
