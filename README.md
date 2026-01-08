# Rock–Paper–Scissors–Plus AI Referee

## Overview
This project implements a minimal AI game referee using Google ADK.
The system enforces game rules, tracks state across turns, and
demonstrates a clear separation between intent understanding,
game logic, and response generation.

---

## State Model
The game state is represented as a structured dictionary containing:
- current round and maximum rounds
- user and bot scores
- bomb usage flags for both players
- game termination flag

State persists across conversational turns and is mutated only via
explicit tools, not through prompt state.

---

## Agent & Tool Design
An ADK Agent is defined to represent the referee’s role and behavior.
Core logic is delegated to explicit tools:

- `validate_move`: validates user input and bomb usage constraints
- `resolve_round`: applies game rules and determines round outcome
- `update_game_state`: mutates scores, round count, and game status

This design keeps orchestration, logic, and state updates clearly separated,
making the system easier to reason about and debug.

---

## Tradeoffs
- Bot move selection is random to keep the focus on agent design
  and state management rather than strategy optimization.
- A CLI-based interaction is used instead of a UI to stay within
  assignment constraints and reduce unnecessary complexity.

---

## Improvements With More Time
- Smarter bot move strategy
- Replay or restart support
- More flexible intent parsing for natural language inputs
- Structured conversation memory instead of global state
