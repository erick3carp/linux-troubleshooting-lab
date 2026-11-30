#!/usr/bin/env bash
# Usage: bash collect-evidence.sh <label>   e.g. baseline, virtio
set -u
dir="$HOME/101-evidence/${1:?give a label}"
mkdir -p "$dir" && cd "$dir" || exit 1

{ date -Is; uname -r; lsb_release -d; systemd-detect-virt; } > meta.txt
systemd-analyze > boot-time.txt
systemd-analyze blame | head -20 > blame.txt
systemd-analyze critical-chain > critical-chain.txt
journalctl -b -p warning --no-pager > journal-warnings.txt
sudo dmesg --level=err,warn > dmesg-warn.txt
timedatectl > clock.txt
timedatectl timesync-status > timesync.txt 2>&1
journalctl -b -u systemd-timesyncd --no-pager > timesyncd-journal.txt
cat /sys/devices/system/clocksource/clocksource0/current_clocksource > clocksource.txt
{ ip -br link; ip -br addr; } > nic.txt
lspci | grep -iE 'ethernet|vga' > pci.txt
sudo cat /etc/netplan/*.yaml > netplan.txt
ls -l