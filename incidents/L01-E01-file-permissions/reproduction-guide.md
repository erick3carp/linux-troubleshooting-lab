# Exercise Reproduction Guide

## Prerequisites

- Isolated Linux virtual machine
- Python 3
- Bash shell
- Ordinary non-root user
- A fresh working copy of inventory-app

Do not perform intentional permission failures on production files.
Do not run the application with sudo.

## 1. Establish a baseline

From the inventory-app directory:

    mkdir -p logs
    touch logs/app.log
    chmod 664 config/app.conf logs/app.log src/app.py
    python3 src/app.py
    echo $?
    cat logs/app.log

Expected: successful execution, exit status 0 and a new log entry.

## 2. Reproduce configuration read failure

    chmod u-r config/app.conf
    stat config/app.conf
    python3 src/app.py
    echo $?
    test -r config/app.conf
    echo $?

Expected: permission denied and application exit status 1.

## 3. Restore configuration access

    chmod u+r config/app.conf
    python3 src/app.py
    echo $?

Expected: successful execution and exit status 0.

## 4. Reproduce log write failure

    chmod u-w logs/app.log
    stat logs/app.log
    python3 src/app.py
    echo $?
    test -w logs/app.log
    echo $?

Expected: configuration loads, but log writing fails.
Application exit status should be 1.

## 5. Restore log access

    chmod u+w logs/app.log
    python3 src/app.py
    echo $?

Expected: successful execution and a new log entry.

## 6. Apply restrictive file permissions

    chmod 400 config/app.conf
    chmod 600 logs/app.log
    chmod 600 src/app.py

## 7. Verify application functionality

    python3 src/app.py
    echo $?
    tail -n 2 logs/app.log

Expected: exit status 0 and a new log entry.

## 8. Verify access controls

    test -r config/app.conf; echo $?
    test -w config/app.conf; echo $?
    test -r logs/app.log; echo $?
    test -w logs/app.log; echo $?
    test -r src/app.py; echo $?
    test -x src/app.py; echo $?

Expected exit statuses, in order:

    0
    1
    0
    0
    0
    1

## 9. Collect evidence

    date -u
    hostname
    whoami
    stat -c '%a %A %U %G %n' config/app.conf logs/app.log src/app.py
    sha256sum config/app.conf logs/app.log src/app.py

The runtime log changes with each successful application run.
Its hash is therefore expected to differ from historical evidence.

Git does not preserve complete Linux permission modes.
Apply the documented permissions explicitly after checkout.

This exercise assumes a single-user environment in which
the ordinary application user owns all three files.
