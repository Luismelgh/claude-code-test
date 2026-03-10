"""
Sender Report Trigger

Provides functionality to trigger and generate reports on senders.
"""

import datetime
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class SenderReport:
    sender_id: str
    triggered_at: datetime.datetime = field(default_factory=datetime.datetime.utcnow)
    status: str = "pending"
    report_data: Optional[dict] = None

    def to_dict(self) -> dict:
        return {
            "sender_id": self.sender_id,
            "triggered_at": self.triggered_at.isoformat(),
            "status": self.status,
            "report_data": self.report_data,
        }


def trigger_sender_report(sender_id: str) -> SenderReport:
    """Trigger a report for the given sender and return the report object."""
    report = SenderReport(sender_id=sender_id)

    # Collect report data
    report.report_data = _collect_sender_data(sender_id)
    report.status = "complete"

    return report


def _collect_sender_data(sender_id: str) -> dict:
    """Collect data for the sender report."""
    return {
        "sender_id": sender_id,
        "report_generated_at": datetime.datetime.utcnow().isoformat(),
        "summary": f"Report for sender '{sender_id}' generated successfully.",
    }


if __name__ == "__main__":
    import sys

    sender = sys.argv[1] if len(sys.argv) > 1 else "default-sender"
    report = trigger_sender_report(sender)
    import json
    print(json.dumps(report.to_dict(), indent=2))
