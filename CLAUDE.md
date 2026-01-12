# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Build and Run Commands

This project uses **uv** for Python package management.

- **Install dependencies:** `uv sync`
- **Run the application:** `uv run python main.py`

## Project Overview

A NiceGUI web application (Python 3.14+) - Report System with left sidebar menu, header, and main content area displaying generated reports in table format.

Entry point is `main.py`.

## Development Workflow

Pri každej zmene kódu dodržuj tieto kroky:

1. **Testuj** - Po každej zmene spusti aplikáciu a over funkčnosť
2. **Dokumentuj** - Aktualizuj všetky relevantné .md súbory (CLAUDE.md, README.md, a iné)
3. **Commitni** - Po úspešnom teste a aktualizácii dokumentácie urob commit
