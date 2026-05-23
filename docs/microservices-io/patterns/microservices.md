---
title: "Microservice Architecture pattern"
source: "https://microservices.io/patterns/microservices.html"
category: "General"
site: "microservices.io"
---

# Microservice Architecture pattern

# Pattern: Microservice Architecture

## Want to learn how to design a microservice architecture?

Take a look at [Assemblage, a microservice architecture definition process](<https://microservices.io/post/architecture/2023/02/09/assemblage-architecture-definition-process.html>). 

In my workshop, you will learn about to use Assemblage to design a microsevice architecture for your application. 

Upcoming public workshop: [Designing Microservices: Responsibilities, APIs and Collaborations](<https://exploreddd.com/workshops/designing-microservices.html>) at Explore DDD 2026.

[ ](<https://microservices.io/post/architecture/2023/02/09/assemblage-architecture-definition-process.html>)

## Context

You are developing a business-critical enterprise application. You need to deliver changes rapidly, frequently and reliably - as measured by the [DORA metrics](<https://microservices.io/articles/glossary#dora-metrics>) \- in order for your business to thrive in today’s volatile, uncertain, complex and ambiguous world. Consequently, your engineering organization is organized into small, loosely coupled, cross-functional teams as described by [Team Topologies](<https://microservices.io/tags/team%20topologies>). Each team delivers software using DevOps practices as defined by the [DevOps handbook](<https://microservices.io/tags/devops>). In particular, it practices continuous deployment. The team delivers a stream of small, frequent changes that are tested by an automated deployment pipeline and deployed into production.

A team is responsible for one or more subdomains. A subdomain is an implementable model of a slice of business functionality, a.k.a. business capability. It consists of business logic, which consists of business entities (a.k.a. DDD aggregates) that implement business rules, and adapters, which communicate with the outside world. A Java-based subdomain, for example, consists of classes organized into packages that’s compiled into a JAR file.

The subdomains implement the application’s behavior, which consists of a set of (system) operations. An operation is invoked in one of three ways: synchronous and asynchronous requests from clients; events published by other applications and services; and the passing of time. It mutates and queries business entities in one or more subdomains.

## Problem

How to organize the subdomains into one or more deployable/executable components?

## Forces

There are five [dark energy forces](<https://microservices.io/post/microservices/2021/11/30/dark-matter-dark-energy.html>):

  * [Simple components](<https://microservices.io/articles/dark-energy-dark-matter/dark-energy/simple-components.html>) \- simple components consisting of few subdomains are easier to understand and maintain than complex components
  * [Team autonomy](<https://microservices.io/articles/dark-energy-dark-matter/dark-energy/team-autonomy.html>) \- a team needs to be able to develop, test and deploy their software independently of other teams
  * [Fast deployment pipeline](<https://microservices.io/articles/dark-energy-dark-matter/dark-energy/fast-deployment-pipeline.html>) \- fast feedback and high deployment frequency are essential and are enabled by a fast deployment pipeline, which in turn requires components that are fast to build and test.
  * [Support multiple technology stacks](<https://microservices.io/articles/dark-energy-dark-matter/dark-energy/multiple-technology-stacks.html>) \- subdomains are sometimes implemented using a variety of technologies; and developers need to evolve the application’s technology stack, e.g. use current versions of languages and frameworks
  * [Segregate by characteristics](<https://microservices.io/articles/dark-energy-dark-matter/dark-energy/segregate-by-characteristics.html>) \- e.g. resource requirements to improve scalability, their availability requirements to improve availability, their security requirements to improve security, etc.

There are five [dark matter forces](<https://microservices.io/post/microservices/2021/11/30/dark-matter-dark-energy.html>):

  * [Simple interactions](<https://microservices.io/articles/dark-energy-dark-matter/dark-matter/simple-interactions.html>) \- an operation that’s local to a component or consists of a few simple interactions between components is easier to understand and troubleshoot than a distributed operation, especially one consisting of complex interactions
  * [Efficient interactions](<https://microservices.io/articles/dark-energy-dark-matter/dark-matter/efficient-interactions.html>) \- a distributed operation that involves lots of network round trips and large data transfers can be too inefficient
  * [Prefer ACID over BASE](<https://microservices.io/articles/dark-energy-dark-matter/dark-matter/prefer-acid-over-base.html>) \- it’s easier to implement an operation as an ACID transaction rather than, for example, eventually consistent sagas
  * [Minimize runtime coupling](<https://microservices.io/articles/dark-energy-dark-matter/dark-matter/minimize-runtime-coupling.html>) \- to maximize the availability and reduce the latency of an operation
  * [Minimize design time coupling](<https://microservices.io/articles/dark-energy-dark-matter/dark-matter/minimize-design-time-coupling.html>) \- reduce the likelihood of changing services in lockstep, which reduces productivity

## Solution

Design an architecture that structures the application as a set of two or more [independently deployable](<https://microservices.io/post/architecture/2022/05/04/microservice-architecture-essentials-deployability.html>), [loosely coupled](<https://microservices.io/post/architecture/2023/03/28/microservice-architecture-essentials-loose-coupling.html>), [components, a.k.a. services](<https://microservices.io/post/microservices/general/2019/02/16/whats-a-service-part-1.html>). Each service consists of one or more subdomains. Each subdomain is part of a single service except for shared library subdomains that are used by multiple services. A service is owned by the team (or teams) that owns the (non-library) subdomains.

An [API gateway](<https://microservices.io/patterns/apigateway.html>) is typically the application’s entry point. Some system operations will be local to a single service, while others will be distributed across multiple services. A distributed system operation is implemented using the [service collaboration patterns](<https://microservices.io/post/patterns/2023/07/29/service-collaboration-patterns.html>).

In order to be independently deployable each service typically has its own source code repository and its own deployment pipeline, which builds, tests and deploys the service.

## Examples

### Fictitious e-commerce application

Let’s imagine that you are building an e-commerce application that takes orders from customers, verifies inventory and available credit, and ships them. The application consists of several components including the StoreFrontUI, which implements the user interface, along with some backend services for checking credit, maintaining inventory and shipping orders. The application consists of a set of services.

### Show me the code

Please see the [example applications developed by Chris Richardson](<http://eventuate.io/exampleapps.html>). These examples on Github illustrate various aspects of the microservice architecture.

## Resulting context

### Benefits

This solution has a number of benefits:

  * Simple services - each service consists of a small number of subdomains - possibly just one - and so is easier to understand and maintain
  * Team autonomy - a team can develop, test and deploy their service independently of other teams
  * Fast deployment pipeline - each service is fast to test since it’s relatively small, and can be deployed independently
  * Support multiple technology stacks - different services can use different technology stacks and can be upgraded independently
  * Segregate subdomains by their characteristics - subdomains can be segregated by their characteristics into separate services in order to improve scalability, availability, security etc

### Drawbacks

This solution has a number of (**potential**) drawbacks:

  * Some distributed operations might be complex, and difficult to understand and troubleshoot
  * Some distributed operations might be potentially inefficient
  * Some operations might need to be implemented using complex, eventually consistent (non-ACID) transaction management since loose coupling requires each [service to have its own database](<https://microservices.io/patterns/data/database-per-service.html>).
  * Some distributed operations might involve tight runtime coupling between services, which reduces their availability.
  * Risk of tight design-time coupling between services, which requires time consuming lockstep changes

### Issues

There are many issues that you must address when designing an architecture.

#### Designing a good (monolithic or microservice) architecture with Assemblage

There are two key issues that you must address. The first issue is whether to use the monolithic or microservice architecture. And then, if you choose to use the microservice architecture, the next key challenge is to define a good [service architecture](<https://microservices.io/post/architecture/2023/09/19/assemblage-part-3-whats-a-service-architecture.html>). You must avoid (or at least minimize) the potential drawbacks: complex, inefficient interactions; complex eventually consistent transactions; and tight runtime coupling.

[Assemblage](<https://microservices.io/post/architecture/2023/02/09/assemblage-architecture-definition-process.html>), is an architecture definition process that uses the [dark energy and dark matter forces](<https://microservices.io/post/architecture/2023/03/26/dark-energy-dark-matter-force-descriptions.html>) to group the subdomains in a way that results in good microservice architecture.

[ ](<https://microservices.io/post/architecture/2023/02/09/assemblage-architecture-definition-process.html>)

The result of applying Assemblage is either a monolithic architecture or a microservice architecture.

The [dark energy and dark matter forces](<https://microservices.io/post/architecture/2023/03/26/dark-energy-dark-matter-force-descriptions.html>) play a major role in shaping the service architecture and also heavily influence the design of the distributed operations mentioned below.

[ ](<https://microservices.io/post/architecture/2023/03/26/dark-energy-dark-matter-force-descriptions.html>)

  
  

#### Designing distributed operations

Another key design challenge when using microservices, is implementing distributed operations, which span multiple services. This is especially challenging since each [service has its own database](<https://microservices.io/patterns/data/database-per-service.html>). The solution is to use the [service collaboration patterns](<https://microservices.io/post/patterns/2023/07/29/service-collaboration-patterns.html>), which implement distributed operations as a series of local transactions:

[ ](<https://microservices.io/post/patterns/2023/07/29/service-collaboration-patterns.html>)

There are four service collaboration patterns:

  * [Saga](<https://microservices.io/patterns/data/saga.html>), which implements a distributed command as a series of local transactions
  * [Command-side replica](<https://microservices.io/patterns/data/cqrs.html>), which replicas read-only data to the service that implements a command
  * [API composition](<https://microservices.io/patterns/data/api-composition.html>), which implements a distributed query as a series of local queries
  * [CQRS](<https://microservices.io/patterns/data/cqrs.html>), which implements a distributed query as a series of local queries

The Saga, Command-side replica and CQRS patterns use asynchronous messaging. Services typically need to use the [Transaction Outbox pattern](<https://microservices.io/patterns/data/transactional-outbox.html>) to atomically update persistent business entities and send a message.

## Related patterns

There are many patterns related to the Microservices architecture pattern. The [Monolithic architecture](<https://microservices.io/monolithic.html>) is an alternative to the microservice architecture. The other patterns in the Microservice architecture architecture pattern address issues that you will encounter when applying this pattern.

  * Sservice collaboration patterns: 
    * [Saga](<https://microservices.io/patterns/data/saga.html>), which implements a distributed command as a series of local transactions
    * [Command-side replica](<https://microservices.io/patterns/data/cqrs.html>), which replicas read-only data to the service that implements a command
    * [API composition](<https://microservices.io/patterns/data/api-composition.html>), which implements a distributed query as a series of local queries
    * [CQRS](<https://microservices.io/patterns/data/cqrs.html>), which implements a distributed query as a series of local queries
  * The [Messaging](<https://microservices.io/patterns/communication-style/messaging.html>) and [Remote Procedure Invocation](<https://microservices.io/patterns/communication-style/rpi.html>) patterns are two different ways that services can communicate.
  * The [Database per Service pattern](<https://microservices.io/data/database-per-service.html>) describes how each service has its own database in order to ensure loose coupling.
  * The [API Gateway pattern](<https://microservices.io/apigateway.html>) defines how clients access the services in a microservice architecture.
  * The [Client-side Discovery](<https://microservices.io/client-side-discovery.html>) and [Server-side Discovery](<https://microservices.io/server-side-discovery.html>) patterns are used to route requests for a client to an available service instance in a microservice architecture.
  * Testing patterns: [Service Component Test](<https://microservices.io/testing/service-component-test.html>) and [Service Integration Contract Test](<https://microservices.io/testing/service-integration-contract-test.html>)
  * [Circuit Breaker](<https://microservices.io/patterns/reliability/circuit-breaker.html>)
  * [Access Token](<https://microservices.io/patterns/security/access-token.html>)
  * Observability patterns: 
    * [Log aggregation](<https://microservices.io/patterns/observability/application-logging.html>)
    * [Application metrics](<https://microservices.io/patterns/observability/application-metrics.html>)
    * [Audit logging](<https://microservices.io/patterns/observability/audit-logging.html>)
    * [Distributed tracing](<https://microservices.io/patterns/observability/distributed-tracing.html>)
    * [Exception tracking](<https://microservices.io/patterns/observability/exception-tracking.html>)
    * [Health check API](<https://microservices.io/patterns/observability/health-check-api.html>)
    * [Log deployments and changes](<https://microservices.io/patterns/observability/log-deployments-and-changes.html>)
  * UI patterns: 
    * [Server-side page fragment composition](<https://microservices.io/patterns/ui/server-side-page-fragment-composition.html>)
    * [Client-side UI composition](<https://microservices.io/patterns/ui/client-side-ui-composition.html>)
  * The [Single Service per Host](<https://microservices.io/deployment/single-service-per-host.html>) and [Multiple Services per Host](<https://microservices.io/deployment/multiple-services-per-host.html>) patterns are two different deployment strategies.
  * Cross-cutting concerns patterns: [Microservice chassis pattern](<https://microservices.io/patterns/microservice-chassis.html>) and [Externalized configuration](<https://microservices.io/patterns/externalized-configuration.html>)

## Known uses

Most large scale web sites including [Netflix](<http://techblog.netflix.com/>), [Amazon](<http://highscalability.com/blog/2007/9/18/amazon-architecture.html>) and [eBay](<http://www.addsimplicity.com/downloads/eBaySDForum2006-11-29.pdf>) have evolved from a monolithic architecture to a microservice architecture.

Netflix, which is a very popular video streaming service that’s responsible for up to 30% of Internet traffic, has a large scale, service-oriented architecture. They handle over a billion calls per day to their video streaming API from over 800 different kinds of devices. Each API call fans out to an average of six calls to backend services.

Amazon.com originally had a two-tier architecture. In order to scale they migrated to a service-oriented architecture consisting of hundreds of backend services. Several applications call these services including the applications that implement the Amazon.com website and the web service API. The Amazon.com website application calls 100-150 services to get the data that used to build a web page.

The auction site ebay.com also evolved from a monolithic architecture to a service-oriented architecture. The application tier consists of multiple independent applications. Each application implements the business logic for a specific function area such as buying or selling. Each application uses X-axis splits and some applications such as search use Z-axis splits. Ebay.com also applies a combination of X-, Y- and Z-style scaling to the database tier.

There are [numerous other examples](<https://microservices.io/articles/whoisusingmicroservices.html>) of companies using the microservice architecture.

# Examples

Chris Richardson has [examples](<http://eventuate.io/exampleapps.html>) of microservices-based applications.

# See also

  * [Jfokus 2020 - Cubes, Hexagons, Triangles, and More - Understanding Microservices](<https://microservices.io/microservices/2020/02/04/jfokus-geometry-of-microservices.html>) \- provides a good introduction to the microservice architecture.
  * [Microservices patterns](<https://microservices.io/book>)