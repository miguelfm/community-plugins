# Upstream

`backend/` is a copy of the Python helper from
[omarchy-mxcontrol](https://github.com/zachwilke/omarchy-mxcontrol) by **Zach Wilke**,
which drives Logitech HID++ devices through Solaar's libraries. The hard part of this
plugin is that helper, and it is his. Local changes are listed below.

| | |
|---|---|
| Upstream | https://github.com/zachwilke/omarchy-mxcontrol |
| Copied at | `0968d77`, 2026-09-08 (v1.6.0) |
| Licence | GPL-2.0-or-later, see `LICENSE` |
| Files | `mxctl.py`, `mxactions.py`, `mxpointer.py` |

SHA-256 of the local backend files. `mxctl.py` differs from upstream by the local changes below;
the other two are byte-identical:

```
1d9202ee1b4f0ffdb680ff1eea932cf891c7e5f042817274f08f5120883db48c  backend/mxctl.py
6f14325f8710bb185adf19712d0acfb7dc2440ea58bbe8c793fcbdd02467a767  backend/mxactions.py
f22cb52bb21e399e40f13fd00f38f661252dd9759013d82b89e03277bfaa3157  backend/mxpointer.py
```

## What is new here

Everything outside `backend/`: the Noctalia service, bar widget and panel (`*.luau`),
the manifest and translations. The upstream QML/JS UI is not used.

## Local changes in `mxctl.py`

- `reapply_saved()` writes the saved Solaar settings back when a device resets (power
  switch, battery swap). The Solaar app does this on device activation; `serve` did not, so
  without the app running a mouse fell back to its default DPI. `serve` checks every
  `RESET_CHECK_SEC` through the HID++ ConfigChange cookie, which a reset clears.
  Before restoring, it checks Solaar's application name on the session bus. While
  Solaar owns the name, the plugin leaves both the settings and the cookie to Solaar.
- `probe_offline_devices()` probes paired devices recorded as offline during the 60 s
  heartbeat via `ping()` to automatically redetect devices that wake up from sleep
  without requiring a manual refresh.
- With Solaar 1.1.20's fixed HID++ software ID (`0x0B`), `import_solaar()` assigns
  `0x0C` to the MX Control process so it can distinguish its own peripheral replies
  from the Solaar application's replies. This was applied after a wrong battery
  feature had been cached for an MX Keys S (`0x1001` instead of `0x1004`).
- `battery_payload()` preserves the zero-valued `BatteryStatus.DISCHARGING` flag
  when serializing status. On 2026-12-23 the MX Keys S showed 1% in the widget while
  the receiver reported 95%. After repairing Solaar's local feature cache and
  restarting the existing helper, both reported 95% while discharging.

Re-apply these changes when copying a newer upstream `mxctl.py`.

## Kept on purpose

- The helper still uses `$XDG_RUNTIME_DIR/omarchy-mx/` and `~/.config/omarchy-mx/`, so
  profiles and actions saved with the Omarchy plugin carry over.
- Commands reach the helper as spool files (`cmd-*.json`) that the service writes
  directly, instead of `mxctl.py write-cmd` on stdin, because Noctalia's `runAsync`
  cannot feed stdin. The file format is the one `write-cmd` produces.

## Updating

Copy the three files from a newer upstream commit, re-apply the local changes, update the
table and hashes above,
then re-check the `status.json` shape and command ops against `shared.luau`.
