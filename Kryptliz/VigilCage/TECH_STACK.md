# Technology Stack — VigilCage

## 1. Core Technologies
| Layer | Technology | Version | Purpose | Verification |
|---|---|---|---|---|
| Language | Python | 3.10+ | Core scripts, backend server, tests | Verified |
| Frontend | HTML5 / CSS3 / Vanilla JS | ES6 | Local web console (`web/index.html`) | Implemented |
| Web Server | `http.server` (`ThreadingHTTPServer`) | Python stdlib | Serves UI and `/api/*` JSON endpoints | Implemented |
| Input Capture | `pynput` | 1.8.2 | Keyboard/mouse hooks & test typing | Verified |
| Process Inspection | `psutil` | 7.2.2 | Process enumeration, `cmdline`/`memory_maps`, kill | Verified |
| Window Context (Optional) | `pywin32` | 312 | Foreground window title (`win32gui`) | Installed |
| Clipboard (Optional) | `pyperclip` | 1.11.0 | Clipboard polling | Installed |

## 2. Package Management
Dependencies are installed via `pip`:
```powershell
python -m pip install pynput pywin32 pyperclip psutil
```

## 3. Related Documentation
- [README.md](README.md) · [ARCHITECTURE.md](ARCHITECTURE.md)
