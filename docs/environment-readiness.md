# L01 - Environment Readiness Report

## Acceptance Summary

- Acceptance date: December 10, 2026
- Environment preparation: Complete
- Audit phases accepted: 9 of 9
- Required Linux tools installed: 22 of 22
- Official troubleshooting exercises completed: 0 of 10
- Disposition: Ready for basic Linux troubleshooting exercises

## Environment Audit

| Phase | Scope | Result |
|---|---|---|
| A01 | Windows host audit | Accepted with exception |
| A02 | VirtualBox audit | Accepted with findings |
| A03 | Ubuntu verification | Accepted |
| A04 | Networking verification | Accepted |
| A05 | System health and stability | Accepted |
| A06 | Security verification | Accepted for isolated lab |
| A07 | Required tools | Accepted |
| A08 | GitHub and documentation | Accepted |
| A09 | Final readiness | Accepted |

## Verified Environment

| Component | Configuration |
|---|---|
| Host OS | Windows 11 Home |
| Hypervisor | VirtualBox 7.2.22 |
| Guest OS | Ubuntu Server 24.04.5 LTS |
| Kernel | 7.0.0-44-generic |
| Virtual CPUs | 1 |
| RAM | 6 GiB |
| Virtual disk | 60 GiB, dynamically allocated |
| Networking | NAT with virtio-net |
| SSH | Host loopback port 2222 |
| Firewall | UFW inactive; isolated lab configuration |

## Controlled Package Maintenance

Before maintenance, an APT upgrade simulation was performed.

Results:

- 61 packages selected for upgrade.
- Zero new packages required.
- Zero packages selected for removal.
- 13 updates deferred due to Ubuntu's phased rollout.
- Pre-maintenance recovery snapshot created.
- Package integrity checks passed after maintenance.
- No broken package dependencies reported.
- Restart requested by libc6 and dbus.
- Controlled system restart completed successfully.

The remaining package list was consistent with all 61
planned upgrades having been applied.

No Ubuntu release upgrade was performed.

## Post-Restart Verification

| Check | Observed result |
|---|---|
| System restart | Successful |
| SSH authentication | Successful |
| Kernel version | Unchanged |
| Virtual CPU count | 1 |
| Reboot requirement | None |
| Failed systemd units | 0 |
| Time synchronization | Synchronized |
| HTTPS connectivity | HTTP 200 |
| Targeted critical kernel warnings | None detected |

### Startup Performance

- Kernel initialization: 3.233 seconds
- Userspace initialization: 6.691 seconds
- Total reported Linux startup: 9.925 seconds

This measurement represents a warm restart and does not
establish a causal performance improvement from maintenance.

## Recovery Checkpoints

| Snapshot | Purpose |
|---|---|
| clean-baseline | Original environment |
| M3-baseline-e1000-vmsvga | Original NIC configuration |
| M3-closed-virtio-first | Earlier investigation checkpoint |
| M3-closed-virtio | Previous investigation checkpoint |
| A09-pre-maintenance | Recovery before package updates |
| L01-lab-ready-baseline | Primary lab recovery checkpoint |

All six snapshots were verified in the VirtualBox inventory.

Snapshot restoration has not been tested. Snapshots are
recovery checkpoints, not independent backups.

## Known Limitations

- Original intermittent boot instability is mitigated,
  but its root cause remains undetermined.
- Single-vCPU operation has been verified under light workloads.
- Heavy workload stability has not been established.
- Windows hypervisor backend performance limitations remain.
- One Windows component store corruption remains documented.
- Historical NAT and IPv6 warnings remain under observation.
- Thirteen phased Ubuntu updates remain deferred.
- UFW is inactive; this baseline is not production-hardened.

These findings do not currently block basic troubleshooting
exercises.

## Safety and Change Management

- Preserve Windows host security settings.
- Perform intentional failures only inside the isolated VM.
- Review configuration changes before implementation.
- Verify recovery after each troubleshooting exercise.
- Keep raw diagnostic evidence outside the public repository.
- Review all published evidence for sensitive information.

## Final Disposition

Environment preparation is accepted for the planned basic
Linux administration and troubleshooting exercises.

The preliminary boot instability investigation remains
separate from the ten official practical exercises.

The next phase is practical exercise approval and execution.