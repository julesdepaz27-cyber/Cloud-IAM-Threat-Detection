# Cloud IAM Least-Privilege & Threat Detection Lab

## Project Overview

A cloud security portfolio project focused on AWS identity and access management, least-privilege policies, threat detection, and incident response.

The project uses simulated CloudTrail events and Python-based security automation to identify security activity requiring investigation.

## Technologies Used

- AWS IAM
- AWS CloudTrail
- Amazon CloudWatch
- Amazon SNS
- Python
- JSON
- Git and GitHub
- Visual Studio Code

## Security Controls

- Least-privilege IAM policies
- Role-based access control design
- Multi-factor authentication enforcement policy
- IAM role trust policies
- Unauthorized API activity detection
- Failed authentication detection
- IAM policy change monitoring
- Security alert configurations

## Testing Results

| Security Test | Result |
|---|---|
| Unauthorized API Activity | Passed |
| Failed Console Login | Passed |
| IAM Policy Change | Passed |
| Normal Activity Classification | Passed |

- Total events analyzed: 4
- Security events flagged: 3
- Normal events: 1
- Expected classifications matched: 4/4

## Architecture

[View Architecture Diagrams](architecture.md)

## Security Documentation

- [Incident Response Report](incident-response/incident-response-report.md)
- [Detection Results](incident-response/detection-results.txt)

## Run the Local Detection Script

Requires Python 3.

```powershell
py .\detect-threats.py
```

## Skills Demonstrated

- Cloud security architecture
- IAM policy development
- Least-privilege access
- Python security automation
- JSON log analysis
- Threat detection
- Security monitoring
- Incident response documentation

## Project Scope and Limitations

This project was developed and tested locally using simulated AWS security events.

No live AWS resources were deployed. IAM policy enforcement, CloudWatch alarm thresholds, and SNS notification delivery have not been tested in a live environment.

## Author

Juliet DePaz

Aspiring Cloud Security Engineer

[GitHub](https://github.com/julesdepaz27-cyber)
