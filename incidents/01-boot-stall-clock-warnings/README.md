# Incident 01: Intermittent boot stall and clock warnings

**Status:** Closed for M3. Root cause **undetermined**. Hypotheses and next tests are listed below.

## Symptom

- The VM sometimes appears to hang for about 14 seconds during early boot, around the initramfs messages.
- The kernel log shows `clocksource: Long readout interval, skipping watchdog check`.
- On the first e1000 boot, `systemd-analyze` reported a kernel phase of 3 min 37 s.
- The stall is **intermittent**. A later cold-start boot did not stall.

## Environment

| Item | Value |
|---|---|
| Guest | Ubuntu Server 24.04 |
| Host | Windows 11, VirtualBox |
| vCPUs / RAM / VRAM | 2 / 6144 MB / 16 MB |
| Graphics | VMSVGA |
| Network | NAT, adapter type changed from e1000 (82540EM) to virtio |
| Paravirt provider | default |
| Execution backend | Windows hypervisor (NEM), see Evidence |

## Evidence

**Boot timing, one boot per NIC type** (`systemd-analyze`, guest clock)

| Measure | e1000 | virtio |
|---|---|---|
| Kernel phase | 3 min 37.055 s | 3.261 s |
| Userspace | 5.069 s | 4.975 s |
| `graphical.target` | 5.025 s | 4.948 s |
| `systemd-networkd-wait-online` | 1.984 s | 1.915 s |
| `timesyncd` start to first NTP contact | about 36 s (wall-clock timestamps) | about 37 s (monotonic timeline) |
| Clocksource | tsc | tsc |

The kernel-phase difference should not be read as a NIC effect. The stall signature also appeared under virtio, and each configuration has only one boot.

**Stalled boot (virtio):** kernel log timestamps jump from 3.39 s to 17.21 s. The watchdog message at 17.21 s reports `wd_nsec` of 13.19 s, which matches the gap.

**Later cold-start boot (virtio, no stall):**
- `systemd-analyze`: 5.837 s kernel + 6.127 s userspace = 11.964 s
- Stopwatch, Start to login prompt: 38.46 s
- `Long readout` still logged, but `wd_nsec` was about 1.0 s

**Virtual clock at power-on (virtio boot, one observation):**
- `journalctl --list-boots`: first entry 21:31:01
- `uptime -s`: 21:36:14
- NTP sync stepped the clock at 21:36:57
- The wall clock appears to have been about 5 minutes behind at boot and then stepped forward.

**Backend:** `VBox.log` shows `HMR3Init: Attempting fall back to NEM: VT-x is not available`, WinHvPlatform imports, and `NEMR3Init: Snail execution mode is active!` (file: `evidence/vbox-log-nem.txt`).

**Evidence files:** `evidence/vbox-log-nem.txt` (committed). The guest-side outputs (`systemd-analyze`, `journalctl`, `pci.txt`) were collected but are not published yet; they are being redacted first.

## Hypotheses

| # | Hypothesis | Status |
|---|---|---|
| H1 | The e1000 NIC emulation is the sole cause | Not supported. The stall signature also appeared under virtio. |
| H2 | Running under the Windows hypervisor backend (NEM) causes the timing problems | Backend confirmed in use. Causal link **untested**. |
| H3 | The vCPU was not scheduled for about 13 s, so the guest clock missed real time | **Untested.** Consistent with the 13.19 s watchdog interval. |
| H4 | The virtual clock is wrong at power-on | **Untested.** One boot started about 5 min behind. |
| H5 | VMSVGA graphics contribute | **Untested.** Graphics were never varied. |

## Tests (one variable each)

**Test 1: NIC e1000 to virtio**
- Expected if e1000 were the cause: the stall would disappear under virtio.
- Held constant: graphics, CPUs, RAM, host.
- Result: the stall signature persisted, and userspace timings were essentially unchanged.
- Limits:
  - One boot per configuration.
  - The e1000 files were collected by hand over about 12 minutes, the virtio files by script.
  - The two `blame.txt` files were taken at different uptimes (about 10 minutes vs about 4 h 40 min after boot), so the timer-driven units that appear only in the virtio list are not comparable. `critical-chain.txt` is the fair comparison.

**Test 2: stopwatch boot (independent clock)**
- Result: no stall occurred, so it could not test H3.
- The 38.46 s stopwatch vs 11.96 s `systemd-analyze` gap is not explained. The stopwatch includes VirtualBox startup, firmware, and bootloader time before the kernel, and the split was not measured.
- Guest vs Windows clock comparison: **not measured**. The guest reported 03:01:44 UTC, but the Windows clock was not read at the same moment. Added to next steps.

## Root cause

Undetermined. Ruled out as the sole cause: the e1000 NIC. Backend identified, causal link untested.

## Fix

None applied. The NIC was left on virtio, but this was not shown to be a fix.

## Verification

The problem will be considered resolved when 3 consecutive boots show no gap larger than 5 s in `journalctl -k -b -o short-monotonic`, and no `Long readout` line reports `wd_nsec` above 2 s. These thresholds are proposed criteria, not measured results.

## Lessons learned

- **Collect evidence before changing anything.** A snapshot is useful only when evidence describes the state it captured.
- **Guest-clock numbers are suspect when the clock is the problem.** A delay estimate computed by subtracting wall-clock times across a clock step was wrong. Monotonic timestamps and an independent stopwatch fix this.
- **Silent flags hide failures.** `curl -s` hid a DNS failure caused by a missing dot in a hostname. `-sS` shows errors.
- **Mistyped flags change meaning.** `curl -fdSL` sent a POST (the 403 came with 2 bytes of upload in the progress meter). The intended flags were `-fsSL`.
- **Check the prompt path before running Git.** `fatal: not a git repository` came from running Git in `C:\Windows\System32` and in `C:\Projects`.
- **Check which file you are editing.** Two files named `README.md` led to the write-up being saved in the repo root instead of the incident folder. `git status` and `git show --stat HEAD` show what a commit really contains.
- **Security software can break tools.** Controlled folder access blocked `git clone` into Documents. The fix was cloning into `C:\Projects`.
- **Line wraps corrupt copied paths.** A wrapped path gave "path not found". Build paths from `$HOME` instead of copying them from output.
- **A negative or partial result is still a result.** Document what is ruled out, what is untested, and what to test next.

## Next steps

- Repeat boots and log what differs between stalled and non-stalled boots (reboot vs cold start, host load, sleep/resume).
- Read the Windows clock and the guest clock at the same moment to test H4.
- Resolve a discrepancy: the 17.2 s screenshot and the 3.261 s `systemd-analyze` figure seem to come from the same boot but do not agree.
- Test the Windows hypervisor hypothesis by disabling the relevant Windows features. This is a host-wide change, so create a restore point first.
- Vary the graphics controller as a separate one-variable test.