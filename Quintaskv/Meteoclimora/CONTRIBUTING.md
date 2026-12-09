# Contributing Guidelines — Meteoclimora

Thank you for your interest in contributing to **Meteoclimora**!

## Prerequisites
- Node.js `>=14.0.0` and npm.
- MongoDB instance.

## Development Setup
1. Clone the repository and install dependencies:
   ```bash
   git clone https://github.com/TheOrionGD/Quintaskv.git
   cd Quintaskv/Meteoclimora
   npm install
   ```
2. Create a `.env` file based on `.env.example`.
3. Start the dev server:
   ```bash
   npm run dev
   ```

## Workflow & Standards
- Keep ES Module syntax (`import`/`export`) consistent with `"type": "module"` in `package.json`.
- Never commit `.env` or real credentials.
