# API Reference — Algorivexara

## 1. API Overview
Algorivexara is a **100% client-side static web application** and does **not** expose or consume any HTTP/REST/GraphQL APIs.

## 2. Internal Execution Interface
Code execution is simulated locally in `script.js` using promise-based functions that mimic asynchronous compiler responses (stdout/stderr) without making network requests.

## 3. Future Extensibility
The promise-based mock runner in `script.js` is structured so it can be replaced with `fetch()` calls to a remote Node.js/Docker execution API in future versions.

---
*Cross-references: [ARCHITECTURE.md](ARCHITECTURE.md) · [TECH_STACK.md](TECH_STACK.md)*
