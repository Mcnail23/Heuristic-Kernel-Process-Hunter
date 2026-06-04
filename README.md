# 🕵️‍♂️ Heuristic-Kernel-Process-Hunter

A high-visibility, lightweight Linux forensic and anti-rootkit utility. This tool cross-references active operating system process tables using raw kernel signaling against the visible `/proc` filesystem layer to dynamically expose hidden binaries and stealth malware.

👑 **Core Developer:** Sudais Ahmad Durani

---

## 🔬 Heuristic Analysis Methodology

Standard monitoring applications (`ps`, `top`, `htop`) depend entirely on reading entries inside the `/proc` directory structure. Advanced rootkits and stealth malware often unlink or hide their process directories from `/proc` to avoid detection while maintaining active execution inside kernel memory space.

This utility breaks through this deception by employing a divergent scanning strategy:
1. **Directory Snapshotted Baseline:** Extracts all active PIDs currently visible within the `/proc` user-space interface.
2. **Direct Kernel Signaling:** Probes the operating system's internal process matrix by broadcasting blank `signal 0` indicators via the `os.kill()` interface.
3. **Race-Condition Filtering:** Automatically filters out high-frequency spawning applications (like multi-threaded web browsers) via a multi-tiered secondary check, leaving a clean, low-false-positive forensic readout.

---

## 📥 Operational Layout & Deployment

### Execution
Run the forensic scanner with elevated administrative credentials to grant permission to target system-wide process rings:

```bash
sudo python3 hunter.py
