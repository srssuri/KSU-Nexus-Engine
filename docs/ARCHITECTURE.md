# Architecture

## Design goals

KSU Nexus Engine is organized around a small trusted core and optional feature packages. It should discover what a device can safely do before presenting controls.

## Layers

1. **Presentation:** dashboard, status cards, guided workflows, accessibility and localization.
2. **Application services:** profile management, diagnostics orchestration, add-on lifecycle, audit history.
3. **Capability registry:** normalized facts about available interfaces, permissions, kernel features, and confidence.
4. **Adapters:** Android framework, KernelSU, CPUFreq, GPU drivers, OEM-specific services, and custom-ROM integrations.
5. **Privileged bridge:** a narrow, audited interface for operations that truly require elevated access.
6. **Persistence:** versioned configuration, backups, logs, and rollback metadata.

## Data flow

A probe produces evidence. The capability registry normalizes that evidence. A feature declares prerequisites and risk. The application evaluates prerequisites and shows the user what is available. A mutation, if implemented, requires preview, consent, execution, verification, and rollback instructions.

## Adapter contract

Adapters should expose facts and typed operations, not arbitrary shell access. Each adapter documents supported versions, expected paths/APIs, failure modes, and test fixtures. Unknown states are treated as unsupported rather than guessed.

## Current implementation

The initial Python package provides host reporting and add-on manifest validation. Android discovery, the UI, privileged IPC, profile application, and OEM adapters remain future work.
