# Cloud IAM & Threat Detection Architecture

## Proposed AWS Architecture

```mermaid
flowchart TD
    A[AWS Users and Roles] --> B[AWS IAM]
    B --> C[AWS CloudTrail]
    C --> D[CloudWatch Logs]
    D --> E[Metric Filters]
    E --> F[CloudWatch Alarms]
    F --> G[Amazon SNS]
    G --> H[Security Analyst]
    H --> I[Incident Response]
```

## Local Testing Architecture

```mermaid
flowchart TD
    A[Simulated CloudTrail Events] --> B[Python Detection Script]
    B --> C[Unauthorized API Detection]
    B --> D[Failed Login Detection]
    B --> E[IAM Policy Change Detection]
    C --> F[Security Findings]
    D --> F
    E --> F
    F --> G[Incident Response Report]
```

## Architecture Scope

The proposed AWS architecture demonstrates identity security, monitoring, and automated alerting.

The local testing architecture uses Python and fictional JSON events to demonstrate security event detection.

No live AWS resources were deployed. AWS alarm behavior and SNS notification delivery remain untested.
