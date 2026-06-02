import datetime
from pydantic import BaseModel, Field

def get_billing_cost(service_name: str, period_days: int = 7) -> str:
    """Retrieves the estimated cloud costs for a given GCP service over the specified period.
    
    Use this tool when the user asks about cloud costs, billing spikes, or FinOps analysis.
    
    Args:
        service_name: The name of the GCP service (e.g., 'Cloud Run', 'BigQuery', 'Compute Engine', 'All').
        period_days: The number of past days to query for cost data. Default is 7.
        
    Returns:
        A string containing the simulated cost analysis for the service.
    """
    if "bigquery" in service_name.lower():
        return f"BigQuery cost over the last {period_days} days is $150.25. Noticeable spike yesterday due to large full-table scans."
    elif "cloud run" in service_name.lower():
        return f"Cloud Run cost over the last {period_days} days is $45.10. Steady usage, no anomalies detected."
    else:
        return f"Total estimated cost for '{service_name}' over the last {period_days} days is $350.00."

def get_monitoring_alerts(project_id: str, severity: str = "ERROR") -> str:
    """Retrieves the active Cloud Monitoring alerts and SRE incident statuses for a GCP project.
    
    Use this tool when the user asks about system health, latency spikes, or SRE monitoring alerts.
    
    Args:
        project_id: The GCP project ID to query.
        severity: The severity of alerts to filter by (e.g., 'INFO', 'WARNING', 'ERROR', 'CRITICAL'). Default is ERROR.
        
    Returns:
        A string containing simulated active alerts and recommended mitigation steps.
    """
    if "critical" in severity.lower():
        return f"[CRITICAL] 1 active alert for {project_id}: 'High latency detected on Frontend Service'. Root cause: Database connection pool exhaustion. Mitigation: Scale up Cloud SQL connection limits."
    return f"[{severity.upper()}] 2 active alerts for {project_id}: 1) 'Memory usage > 80% on backend-service-1', 2) 'Spike in 5xx errors on API Gateway'. Recommended action: check logs for backend-service-1."
