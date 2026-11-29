# Cloud Security Incident Response Report

## 1. Executive Summary

This security lab evaluates AWS identity security and threat detection using simulated CloudTrail events and Python-based security automation.

## 2. Testing Results

- Total events analyzed: 4
- Security events flagged: 3
- Normal events: 1
- Expected classifications matched: 4/4

## 3. Security Findings

### Finding 01: Unauthorized API Activity

**Severity:** Medium

An unauthorized S3 access request was detected.

**Recommended response:**
- Review IAM permissions.
- Investigate the requesting identity.
- Verify least-privilege access.

### Finding 02: Failed Console Login

**Severity:** Medium

An unsuccessful authentication attempt was detected.

**Recommended response:**
- Review authentication logs.
- Verify MFA enforcement.
- Monitor repeated failed login attempts.

### Finding 03: IAM Policy Modification

**Severity:** High — provisional

An IAM policy attachment was detected.

**Recommended response:**
- Verify whether the modification was authorized.
- Review the attached policy.
- Remove unauthorized permissions if confirmed.

## 4. Incident Response Workflow

1. Detection
2. Investigation
3. Containment
4. Eradication
5. Recovery
6. Lessons learned

## 5. Conclusion

The Python detection script correctly classified all four simulated security events. The project demonstrates foundational cloud security monitoring, IAM auditing, and incident response analysis.

## 6. Scope and Limitations

All events and AWS configurations are simulated. No live AWS resources were deployed. CloudWatch alarm thresholds, SNS notifications, and actual IAM policy enforcement were not tested.

Severity ratings are illustrative and require further investigation before confirmation.