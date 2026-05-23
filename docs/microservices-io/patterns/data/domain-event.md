---
title: "Pattern: Domain event"
source: "https://microservices.io/patterns/data/domain-event.html"
category: "Data"
site: "microservices.io"
---

# Pattern: Domain event

From Domain-Driven Design (DDD).

## Context

A service often needs to publish events when it updates its data. These events might be needed, for example, to update a [CQRS view](<https://microservices.io/cqrs.html>). Alternatively, the service might participate in an choreography-based [saga](<https://microservices.io/saga.html>), which uses events for coordination.

## Problem

How does a service publish an event when it updates its data?

## Solution

Organize the business logic of a service as a collection of DDD [aggregates](<https://microservices.io/aggregate.html>) that emit domain events when they created or updated. The service publishes these domain events so that they can be consumed by other services.

## Related patterns

  * The [Saga](<https://microservices.io/saga.html>) and [CQRS](<https://microservices.io/cqrs.html>) patterns create the need for this pattern
  * The [Aggregate pattern](<https://microservices.io/aggregate.html>) is used to structure the business logic
  * The [Transactional outbox pattern](<https://microservices.io/transactional-outbox.html>) is used to publish events as part of a database transaction
  * [Event sourcing](<https://microservices.io/event-sourcing.html>) is sometimes used to publish domain events

## See also

  * My book [Microservices patterns](<https://microservices.io/book>) describes this pattern in a lot more detail.