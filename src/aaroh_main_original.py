
import sqlite3
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional
from uuid import uuid4
from datetime import datetime, timezone

app = FastAPI(
    title="AAROH API",
    description="Disaster relief coordination and family check-ins",
    version="1.0.0"
)


DATABASE_NAME = "aaroh.db"


def get_db_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_db_connection()

    connection.execute("""
        
        CREATE TABLE IF NOT EXISTS relief_requests (
            request_id TEXT PRIMARY KEY,
            camp_location TEXT NOT NULL,
            item TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            urgency TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Pending',
            created_at TEXT NOT NULL
        )
    """)


    connection.commit()
    connection.close()


initialize_database()



class DisasterReport(BaseModel):
    category: str
    description: str
    location: str
    urgency: str
    people_affected: Optional[int] = 1

    
class ReliefRequest(BaseModel):
    camp_location: str
    item: str
    quantity: int
    urgency: str



@app.get("/")
def home():
    from pathlib import Path
    page = Path(__file__).parent / "index.html"
    return FileResponse(str(page))



@app.get("/reports")
def get_reports():
    connection = get_db_connection()

    rows = connection.execute(
        "SELECT * FROM disaster_reports ORDER BY created_at DESC"
    ).fetchall()

    reports = [dict(row) for row in rows]
    connection.close()

    return {
        "total_reports": len(reports),
        "reports": reports
    }




@app.post("/reports")
def create_report(report: DisasterReport):
    new_report = {
        "report_id": str(uuid4()),
        "category": report.category,
        "description": report.description,
        "location": report.location,
        "urgency": report.urgency,
        "people_affected": report.people_affected,
        "status": "Received",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    connection = get_db_connection()

    connection.execute(
        """
        INSERT INTO disaster_reports (
            report_id, category, description, location,
            urgency, people_affected, status, created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            new_report["report_id"],
            new_report["category"],
            new_report["description"],
            new_report["location"],
            new_report["urgency"],
            new_report["people_affected"],
            new_report["status"],
            new_report["created_at"]
        )
    )

    connection.commit()
    connection.close()

    return {
        "message": "Disaster report received successfully",
        "report": new_report
    }


@app.patch("/reports/{report_id}/status")
def update_report_status(report_id: str, status: str):
    allowed_statuses = [
        "Received",
        "Under Review",
        "Response Dispatched",
        "Resolved"
    ]

    if status not in allowed_statuses:
        return {
            "error": "Invalid status",
            "allowed_statuses": allowed_statuses
        }

    connection = get_db_connection()

    cursor = connection.execute(
        "UPDATE disaster_reports SET status = ? WHERE report_id = ?",
        (status, report_id)
    )

    connection.commit()
    updated = cursor.rowcount
    connection.close()

    if updated == 0:
        return {"error": "Report not found"}

    return {
        "message": "Report status updated successfully",
        "report_id": report_id,
        "status": status
    }



@app.post("/relief-requests")
def create_relief_request(request: ReliefRequest):
    new_request = {
        "request_id": str(uuid4()),
        "camp_location": request.camp_location,
        "item": request.item,
        "quantity": request.quantity,
        "urgency": request.urgency,
        "status": "Pending",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    connection = get_db_connection()

    connection.execute(
        """
        INSERT INTO relief_requests (
            request_id, camp_location, item,
            quantity, urgency, status, created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            new_request["request_id"],
            new_request["camp_location"],
            new_request["item"],
            new_request["quantity"],
            new_request["urgency"],
            new_request["status"],
            new_request["created_at"]
        )
    )

    connection.commit()
    connection.close()

    return {
        "message": "Relief request submitted successfully",
        "request": new_request
    }



@app.get("/relief-requests")
def get_relief_requests():
    connection = get_db_connection()

    rows = connection.execute(
        "SELECT * FROM relief_requests ORDER BY created_at DESC"
    ).fetchall()

    requests = [dict(row) for row in rows]
    connection.close()

    return {
        "total_requests": len(requests),
        "requests": requests
    }



@app.patch("/relief-requests/{request_id}/status")
def update_relief_request_status(request_id: str, status: str):
    allowed_statuses = [
        "Pending",
        "Assigned",
        "Dispatched",
        "Delivered"
    ]

    if status not in allowed_statuses:
        return {
            "error": "Invalid status",
            "allowed_statuses": allowed_statuses
        }

    connection = get_db_connection()

    cursor = connection.execute(
        "UPDATE relief_requests SET status = ? WHERE request_id = ?",
        (status, request_id)
    )

    connection.commit()
    updated = cursor.rowcount
    connection.close()

    if updated == 0:
        return {"error": "Relief request not found"}

    return {
        "message": "Relief request status updated successfully",
        "request_id": request_id,
        "status": status
    }



@app.get("/dashboard/summary")
def get_dashboard_summary():
    connection = get_db_connection()

    total_requests = connection.execute(
        "SELECT COUNT(*) FROM relief_requests"
    ).fetchone()[0]

    status_counts = connection.execute(
        """
        SELECT status, COUNT(*) AS count
        FROM relief_requests
        GROUP BY status
        """
    ).fetchall()

    urgent_requests = connection.execute(
        """
        SELECT COUNT(*)
        FROM relief_requests
        WHERE urgency = 'High'
          AND status != 'Delivered'
        """
    ).fetchone()[0]

    connection.close()

    return {
        "total_requests": total_requests,
        "status_counts": {
            row["status"]: row["count"]
            for row in status_counts
        },
        "urgent_requests_pending": urgent_requests
    }


