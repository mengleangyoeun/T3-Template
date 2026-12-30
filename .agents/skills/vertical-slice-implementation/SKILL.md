---
name: vertical-slice-implementation
description: Split a multi-layer feature into small end-to-end increments and verify each increment across its affected interfaces.
---

# Skill: Vertical-Slice Implementation

## Goal
Deliver a small, end-to-end piece of working behavior rather than a large batch of disconnected layers.

## Method
1. Select the smallest user-visible or system-verifiable slice.
2. Identify its UI/API/domain/data touchpoints.
3. Define interfaces and error behavior.
4. Implement the slice with focused tests.
5. Verify it before starting the next slice.
6. Keep each diff reviewable.

## Guardrails
- Do not build speculative abstractions.
- Do not widen scope without recording why.
- Keep compatibility with existing routes, schemas, and assets.
- Prefer existing dependencies and patterns.
