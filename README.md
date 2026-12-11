# Linux Fundamentals & Troubleshooting Lab

## Project Overview

A hands-on Linux administration and troubleshooting
lab designed to develop practical skills relevant to
Cloud Support, IT Operations, Software Engineering,
and DevOps.

The project uses an isolated Ubuntu Server virtual
machine to investigate realistic technical incidents,
collect diagnostic evidence, identify potential root
causes, implement controlled corrections, and verify
system recovery.

## Project Status

- Environment preparation: Completed (December 10, 2026)
- Environment audit: 9 of 9 phases accepted
- Required Linux tools: 22 of 22 installed
- Lab readiness: Verified for basic troubleshooting exercises
- Practical exercise approval: Pending
- Official troubleshooting exercises: 0 of 10 completed
- Preliminary boot instability investigation: Mitigated
- Original boot instability root cause: Undetermined

## Technical Environment

| Component | Configuration |
|---|---|
| Host OS | Windows 11 Home |
| Hypervisor | Oracle VirtualBox 7.2.22 |
| Guest OS | Ubuntu Server 24.04.5 LTS |
| Virtual CPUs | 1 |
| Memory | 6 GB |
| Virtual disk | 60 GB dynamically allocated |
| Networking | NAT with virtio-net |
| Remote administration | OpenSSH via localhost:2222 |
| Linux kernel | 7.0.0-44-generic |
| Recovery snapshot | L01-lab-ready-baseline |
| Version control | Git and GitHub |

## Environment Readiness

The lab environment has completed infrastructure verification,
controlled package maintenance, and post-restart validation.

See the [Environment Readiness Report](docs/environment-readiness.md)
for acceptance results, recovery checkpoints, and known limitations.

## Learning Objectives

- Linux command-line administration
- File systems, storage, and permissions
- User and group management
- Process and resource monitoring
- TCP/IP, DNS, HTTP, and SSH troubleshooting
- Systemd service management
- Package and dependency management
- Firewall and security configuration
- Bash scripting and automation
- Technical incident documentation

## Troubleshooting Methodology

1. Understand the reported problem.
2. Reproduce the failure safely.
3. Collect diagnostic evidence.
4. Identify possible root causes.
5. Test the most likely explanation.
6. Apply a controlled correction.
7. Verify system recovery.
8. Document findings and lessons learned.

## Incident Reports

| Incident | Description | Status |
|---|---|---|
| [01](incidents/01-boot-stall-clock-warnings/README.md) | Intermittent boot stalls and clock warnings | Mitigated; root cause undetermined |

The preliminary boot investigation is separate from
the ten planned troubleshooting exercises.

## Repository Structure

- `incidents/` - Technical incident reports and reviewed evidence.
- `scripts/` - Diagnostic and automation scripts.
- `docs/` - Environment readiness and technical documentation.
- `README.md` - Project overview and progress.
- `.gitignore` - Repository exclusion rules.

## Security and Safety

- Experiments are performed inside an isolated VM.
- Windows host security features are preserved.
- VM snapshots provide recovery checkpoints.
- Raw diagnostic evidence is stored outside the repository.
- Published evidence must be reviewed for sensitive information.
- Configuration changes require verification.

## Career Relevance

This project develops practical competencies applicable to:

- Cloud Support Engineer
- Technical Support Engineer
- Application Support Analyst
- Linux System Administrator
- Junior DevOps Engineer
- IT Operations Engineer
- Software Developer

## Author

Erick Carpio

Computer Programming and Analysis student at
Daytona State College.
