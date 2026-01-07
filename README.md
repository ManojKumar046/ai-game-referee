# AI Game Referee – Rock–Paper–Scissors–Plus
Minimal AI game referee built with Google ADK

# Overview

This project implements a minimal conversational game referee for a best-of-three Rock–Paper–Scissors–Plus game using Google ADK. The system enforces game rules, tracks state across turns, handles invalid inputs gracefully, and ends the game automatically after three rounds. The focus is on clear state modeling, deterministic logic, and explainable agent behavior rather than UI or strategy complexity.

# Design Approach

The solution is structured around three core principles:

## Explicit State Management
All game state is stored in a single external state object that persists across turns. No game state is embedded in prompts or implicit agent memory.

## Deterministic Logic with Clear Boundaries
Game rules, validation, and state updates are implemented as plain Python functions. These functions are registered with the Google ADK agent as callable tools, ensuring that all critical logic is explicit, testable, and easy to reason about.

## Simple Agent Orchestration
A single ADK agent is used as an orchestrator. The agent does not contain business logic or hidden state. It coordinates the flow of the game by invoking deterministic functions and allowing the outer loop to handle conversational interaction.

# State Model
The game maintains a single persistent state object outside the agent. This state tracks:

1. Current round number (with a maximum of three rounds)

2. User and bot scores

3. One-time bomb usage for each player

4. Game completion status

All state mutations occur through a dedicated state update function. No state is stored implicitly in prompts or agent memory, which keeps the system predictable and easy to reason about.

# Agent and Tool Design
 A single Google ADK agent is used as an orchestrator. The agent is registered with explicit Python functions that act as tools:

1. validate_move handles input validation and enforces constraints such as one-time bomb usage.

2. resolve_round contains pure game logic to determine the winner of each round.

3. update_game_state mutates the persistent state by updating scores, tracking rounds, and determining when the game ends.

The agent itself does not implement business logic or store state. Its role is to coordinate the flow of the game and invoke deterministic functions, keeping responsibilities clearly separated.

# Game Flow

1. Game rules are explained briefly at startup.

2. The user is prompted for a move each round.

3. Input is validated and interpreted.

4. The bot selects a valid move based on remaining constraints.

5. The round outcome is resolved and explained.

6. Game state is updated and displayed.

7. After three rounds, the game ends automatically with a clear final result.

Invalid inputs consume a round, as required.

# Tradeoffs

1. Bot move selection is random rather than strategic to keep the focus on rule enforcement and state handling.

2. The interface is CLI-based, avoiding UI frameworks, databases, or external services as specified.

3. Conversational responses are handled in the outer loop instead of within the agent to maintain explicit control over state and flow.

# Future Improvements

With more time, this system could be extended by:

1. Introducing smarter bot strategies without changing the core architecture

2. Adding structured logging for better observability and debugging

3. Generalizing the framework to support additional games using the same state-driven pattern
