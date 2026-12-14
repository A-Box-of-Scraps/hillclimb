# Hillclimb

Hillclimb is a way for humans and agents to improve a project together. Start
by trying something that should work. Record the gap, change the project and
try the same thing again. Keep a check for improvements worth protecting.

## Purpose

Producing work can be much faster than reviewing it. A human coordinating
several agents needs to know what changed, why it matters and how to tell
whether it works without reading every diff or reconstructing every conversation.

An issue describes one verifiable gap. A batch groups issues when the combined
result needs coordination or human review. The human can inspect a demonstration,
question a design choice or examine a small part of the work in depth.

## Boundaries

Hillclimb fits work where candidates can be evaluated reliably and cheaply
enough to iterate quickly. That might mean restarting an application offline,
checking a proof or comparing a simulation with a reference result.

The methodology does not schedule agents, prescribe a model or define quality
for every project. The templates and scripts are one adaptable implementation.
A passing gate makes a candidate eligible for integration. It cannot decide
whether a batch was worth accepting.

## Principles

- Describe what should become possible before deciding how to build it.
- Keep evidence, decisions and current design distinct. Preserve what another
  contributor would otherwise have to rediscover.
- Let contributors explore in parallel. Integrate one verified change at a
  time against the latest baseline for each target.
- Keep people accountable for consequential choices and batch acceptance.
- Use missed failures to improve verification. Remove process that costs
  more attention than it saves.
