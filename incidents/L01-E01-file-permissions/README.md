# L01-E01 - Linux File Permissions and Application Troubleshooting

## Overview

A hands-on Linux troubleshooting exercise involving a Python
application experiencing configuration read and log write failures.

Both simulated incidents were investigated, diagnosed, corrected,
and functionally verified in an isolated Ubuntu Server VM.

## Environment

- Windows 11 host
- Oracle VirtualBox
- Ubuntu Server 24.04 LTS
- Python 3
- SSH and SCP
- Git and PowerShell

## Results

| Acceptance criterion | Result |
|---|---|
| Configuration read failure resolved | PASS |
| Application log write failure resolved | PASS |
| Non-root application execution | PASS |
| Security acceptance tests | 6/6 PASS |
| Evidence integrity verification | 3/3 PASS |

## Final file permissions

| File | Mode |
|---|---|
| config/app.conf | 400 |
| logs/app.log | 600 |
| src/app.py | 600 |

## Skills demonstrated

- Linux filesystem administration
- File ownership and permissions
- Application troubleshooting
- Least-privilege configuration
- Python exception handling
- SSH and SCP
- SHA-256 integrity verification
- PowerShell automation
- Technical incident documentation

## Documentation

- [Incident report](incident-report.md)
- [Reproduction guide](reproduction-guide.md)
- [Final verification](evidence/final-verification.txt)
- [Application log evidence](evidence/application-log.txt)
- [Evidence checksums](evidence/sha256-checksums.txt)

## Scope

This is a simulated troubleshooting exercise conducted in an
isolated, single-user laboratory environment, not a production incident.

Technical exercise completed on December 13, 2026 (Eastern Time).
