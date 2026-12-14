# Technical Incident Report

## Incident identification

- Exercise: L01-E01
- Application: InventoryApp
- Server: l01-ubuntu-server
- Execution identity: labadmin
- Classification: Simulated application permission failures

## Incident A - Configuration read failure

The application failed while attempting to read config/app.conf.

The owner read permission was removed using chmod u-r.
The permission mode changed from 664 to 264.

Diagnostic results:

- File existence: confirmed
- Owner read access: denied
- Owner write access: available
- Operating system error: Errno 13 (EACCES)
- Application exit status: 1

Corrective action:

    chmod u+r config/app.conf

The original permission mode of 664 was restored.
Subsequent successful application execution confirmed recovery.

## Incident B - Log write failure

The application successfully read its configuration but failed
while attempting to append to logs/app.log.

Diagnostic results:

- File existence: confirmed
- Read access: available
- Write access: denied
- Operating system error: Errno 13 (EACCES)
- Application exit status: 1
- Existing log entries preserved: 3

Corrective action:

    chmod u+w logs/app.log

Permission mode 664 was restored.
Application execution returned status 0.
The log count increased from three to four.

## Security hardening

After functional recovery, the following permission policy
was implemented:

    chmod 400 config/app.conf
    chmod 600 logs/app.log
    chmod 600 src/app.py

The application continued operating without root privileges.
All six security acceptance tests passed.
The application successfully generated its fifth log entry.

## Evidence preservation

The application configuration, Python source and historical
log were transferred to Windows using SCP.

All three SHA-256 fingerprints matched their original
Linux fingerprints.

## Evidence limitations

- The failed-state mode of 464 in Incident B was inferred,
  rather than directly captured using stat.
- The exact failure-inducing command for Incident B was
  not independently captured in the submitted output.
- The immediate recovery exit status for Incident A was
  not recorded, but later successful executions verified recovery.
- Access tests were performed using the application owner.
- Separate user identities and directory-level hardening
  were outside the scope of this exercise.
- Git does not preserve complete Linux permission metadata.

## Lessons learned

1. Collect diagnostic evidence before making changes.
2. Understand owner, group and other permission precedence.
3. Apply targeted permission corrections.
4. Verify application behavior after recovery.
5. Distinguish operating system errors from application exit codes.
6. Distinguish content integrity from access-control metadata.
7. Separate incident recovery from security hardening.

## Resolution

Both simulated incidents were successfully resolved.
Technical completion was verified on December 13, 2026,
Eastern Time.
