from datetime import UTC, datetime
from typing import Literal

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


app = FastAPI(title="Infrastructure Audit and Compliance API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080", "http://127.0.0.1:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AuditEvent(BaseModel):
    id: str
    service: str
    severity: Literal["low", "medium", "high", "critical"]
    finding: str
    remediated: bool
    timestamp: datetime


class ControlStatus(BaseModel):
    control_id: str
    description: str
    status: Literal["pass", "fail", "warning"]
    owner: str


class ComplianceReport(BaseModel):
    framework: str = Field(examples=["SOC2", "ISO27001", "NIST"])
    generated_at: datetime
    controls: list[ControlStatus]


AUDIT_EVENTS: list[AuditEvent] = [
    AuditEvent(
        id="AUD-001",
        service="network",
        severity="high",
        finding="Public ingress rule allows 0.0.0.0/0 on SSH",
        remediated=False,
        timestamp=datetime.now(UTC),
    ),
    AuditEvent(
        id="AUD-002",
        service="storage",
        severity="medium",
        finding="S3 bucket logging not enabled for artifacts bucket",
        remediated=True,
        timestamp=datetime.now(UTC),
    ),
]

COMPLIANCE_CONTROLS: list[ControlStatus] = [
    ControlStatus(
        control_id="CC6.1",
        description="Logical and physical access controls are enforced",
        status="pass",
        owner="IAM Team",
    ),
    ControlStatus(
        control_id="CC7.2",
        description="Configuration changes are monitored and alerting is enabled",
        status="warning",
        owner="Platform Team",
    ),
    ControlStatus(
        control_id="A.12.6.1",
        description="Technical vulnerability management program is active",
        status="fail",
        owner="Security Engineering",
    ),
]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/audits", response_model=list[AuditEvent])
def list_audits() -> list[AuditEvent]:
    return AUDIT_EVENTS


@app.get("/api/compliance/status", response_model=ComplianceReport)
def compliance_status() -> ComplianceReport:
    return ComplianceReport(
        framework="SOC2",
        generated_at=datetime.now(UTC),
        controls=COMPLIANCE_CONTROLS,
    )
