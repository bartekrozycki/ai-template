# A Pattern Language for Microservices

Source: https://microservices.io/patterns/index.html

---

## Architectural Style

Which architectural style should you choose for an application?

- [Monolithic architecture](https://microservices.io/patterns/monolithic.html) — architect an application as a single deployable unit
- [Microservice architecture](https://microservices.io/patterns/microservices.html) — architect an application as a collection of independently deployable, loosely coupled services

---

## Service Boundaries

How to decompose an application into services?

- [Decompose by business capability](https://microservices.io/patterns/decomposition/decompose-by-business-capability.html) — define services corresponding to business capabilities
- [Decompose by subdomain](https://microservices.io/patterns/decomposition/decompose-by-subdomain.html) — define services corresponding to DDD subdomains
- [Self-contained Service](https://microservices.io/patterns/decomposition/self-contained-service.html) — design services to handle synchronous requests without waiting for other services to respond
- [Service per team](https://microservices.io/patterns/decomposition/service-per-team.html)

---

## Refactoring to Services

- [Strangler Application](https://microservices.io/patterns/refactoring/strangler-application.html)
- [Anti-corruption layer](https://microservices.io/patterns/refactoring/anti-corruption-layer.html)

---

## Service Collaboration

How to implement operations that span multiple services?

- [Database per Service](https://microservices.io/patterns/data/database-per-service.html) — each service has its own private database
- [Shared database](https://microservices.io/patterns/data/shared-database.html) — services share a database
- [Saga](https://microservices.io/patterns/data/saga.html) — use sagas, which are sequences of local transactions, to maintain data consistency across services
- [Command-side replica](https://microservices.io/patterns/data/command-side-replica.html) — maintain a queryable replica of data in a service that implements a command
- [API Composition](https://microservices.io/patterns/data/api-composition.html) — implement queries by invoking the services that own the data and performing an in-memory join
- [CQRS](https://microservices.io/patterns/data/cqrs.html) — implement queries by maintaining one or more materialized views that can be efficiently queried
- [Domain event](https://microservices.io/patterns/data/domain-event.html) — publish an event whenever data changes
- [Event sourcing](https://microservices.io/patterns/data/event-sourcing.html) — persist aggregates as a sequence of events
- [Aggregate](https://microservices.io/patterns/data/aggregate.html)

---

## Transactional Messaging

How to send messages as part of a database transaction?

- [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html)
- [Transaction log tailing](https://microservices.io/patterns/data/transaction-log-tailing.html)
- [Polling publisher](https://microservices.io/patterns/data/polling-publisher.html)

---

## Testing

How to test services?

- [Consumer-driven contract test](https://microservices.io/patterns/testing/service-integration-contract-test.html) — a test suite for a service that is written by the developers of another service that consumes it
- [Consumer-side contract test](https://microservices.io/patterns/testing/consumer-side-constract-test.html) — a test suite for a service client that verifies it can communicate with the service
- [Service component test](https://microservices.io/patterns/testing/service-component-test.html) — a test suite that tests a service in isolation using test doubles for any services that it invokes

---

## Deployment

How to deploy an application's services?

- [Multiple service instances per host](https://microservices.io/patterns/deployment/multiple-services-per-host.html) — deploy multiple service instances on a single host
- [Service instance per host](https://microservices.io/patterns/deployment/single-service-per-host.html) — deploy each service instance in its own host
- [Service instance per VM](https://microservices.io/patterns/deployment/service-per-vm.html) — deploy each service instance in its VM
- [Service instance per Container](https://microservices.io/patterns/deployment/service-per-container.html) — deploy each service instance in its container
- [Serverless deployment](https://microservices.io/patterns/deployment/serverless-deployment.html) — deploy a service using a serverless deployment platform
- [Service deployment platform](https://microservices.io/patterns/deployment/service-deployment-platform.html) — deploy services using a highly automated deployment platform that provides a service abstraction
- [Sidecar](https://microservices.io/patterns/deployment/sidecar.html)
- [Service mesh](https://microservices.io/patterns/deployment/service-mesh.html)

---

## Cross-Cutting Concerns

How to handle cross-cutting concerns?

- [Microservice chassis](https://microservices.io/patterns/microservice-chassis.html) — a framework that handles cross-cutting concerns and simplifies the development of services
- [Externalized configuration](https://microservices.io/patterns/externalized-configuration.html) — externalize all configuration such as database location and credentials
- [Service Template](https://microservices.io/patterns/service-template.html) — a template that implements standard cross-cutting concerns and is intended to be copied by a developer to quickly start developing a new service

---

## Communication Styles

Which mechanisms do services use to communicate with each other and their external clients?

- [Remote Procedure Invocation](https://microservices.io/patterns/communication-style/rpi.html) — use an RPI-based protocol for inter-service communication
- [Messaging](https://microservices.io/patterns/communication-style/messaging.html) — use asynchronous messaging for inter-service communication
- [Domain-specific protocol](https://microservices.io/patterns/communication-style/domain-specific.html) — use a domain-specific protocol
- [Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html) — ensure that message consumers can cope with being invoked multiple times with the same message

---

## External API

How do external clients communicate with the services?

- [API gateway](https://microservices.io/patterns/apigateway.html) — a service that provides each client with a unified interface to services
- [Backend for front-end](https://microservices.io/patterns/apigateway.html) — a separate API gateway for each kind of client

---

## Service Discovery

How does the client of an RPI-based service discover the network location of a service instance?

- [Client-side discovery](https://microservices.io/patterns/client-side-discovery.html) — client queries a service registry to discover the locations of service instances
- [Server-side discovery](https://microservices.io/patterns/server-side-discovery.html) — router queries a service registry to discover the locations of service instances
- [Service registry](https://microservices.io/patterns/service-registry.html) — a database of service instance locations
- [Self registration](https://microservices.io/patterns/self-registration.html) — service instance registers itself with the service registry
- [3rd party registration](https://microservices.io/patterns/3rd-party-registration.html) — a 3rd party registers a service instance with the service registry

---

## Reliability

How to prevent a network or service failure from cascading to other services?

- [Circuit Breaker](https://microservices.io/patterns/reliability/circuit-breaker.html) — invoke a remote service via a proxy that fails immediately when the failure rate of the remote call exceeds a threshold

---

## Security

How to communicate the identity of the requestor to the services that handle the request?

- [Access Token](https://microservices.io/patterns/security/access-token.html) — a token that securely stores information about the user that is exchanged between services

---

## Observability

How to understand the behavior of an application and troubleshoot problems?

- [Log aggregation](https://microservices.io/patterns/observability/application-logging.html) — aggregate application logs
- [Application metrics](https://microservices.io/patterns/observability/application-metrics.html) — instrument a service's code to gather statistics about operations
- [Audit logging](https://microservices.io/patterns/observability/audit-logging.html) — record user activity in a database
- [Distributed tracing](https://microservices.io/patterns/observability/distributed-tracing.html) — instrument services with code that assigns each external request a unique identifier that is passed between services
- [Exception tracking](https://microservices.io/patterns/observability/exception-tracking.html) — report all exceptions to a centralized exception tracking service that aggregates and tracks exceptions and notifies developers
- [Health check API](https://microservices.io/patterns/observability/health-check-api.html) — service API (e.g. HTTP endpoint) that returns the health of the service and is intended to be pinged by a monitoring service
- [Log deployments and changes](https://microservices.io/patterns/observability/log-deployments-and-changes.html)

---

## UI Design

How to implement a UI screen or page that displays data from multiple services?

- [Server-side page fragment composition](https://microservices.io/patterns/ui/server-side-page-fragment-composition.html) — build a webpage on the server by composing HTML fragments generated by multiple, business capability/subdomain-specific web applications
- [Client-side UI composition](https://microservices.io/patterns/ui/client-side-ui-composition.html) — build a UI on the client by composing UI fragments rendered by multiple, business capability/subdomain-specific UI components
