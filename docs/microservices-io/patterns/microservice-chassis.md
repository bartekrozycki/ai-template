---
title: "Pattern: Microservice chassis"
source: "https://microservices.io/patterns/microservice-chassis.html"
category: "General"
site: "microservices.io"
---

# Pattern: Microservice chassis

## Context

## Problem

How can a team quickly create and setup a maintainable code base for a production-ready service so they can start developing its business logic?

## Forces

  * A service must implement 
    * Build logic that builds, and tests the application and also packages into a production-ready format, such as a Docker container image.
    * Cross-cutting concerns such as externalized configuration, logging, health checks, metrics, service registration and discovery, circuit breakers. There are also cross-cutting concerns that are specific to the technologies that the microservices uses.
  * Creating a new microservice should be fast and easy
  * It should be fast and straightforward to update existing services when the requirements for build logic and cross-cutting concerns change.

Create a microservice chassis framework that can be foundation for developing your microservices. The chassis implements

  * Reusable build logic that builds, and tests a service. This includes, for example, Gradle Plugins.
  * Mechanisms that handle cross-cutting concerns. The chassis typically assembles and configures a collection of frameworks and libraries that implement this functionality.

The [Service Template](<https://microservices.io/service-template.html>) is a sample service that uses the microservice chassis.

Examples of frameworks that are the starting point for creating a microservice chassis:

  * Java 
    * [Spring Boot](<http://projects.spring.io/spring-boot/>) and [Spring Cloud](<http://cloud.spring.io/>)
    * [Dropwizard](<https://dropwizard.github.io/>)
  * Go 
    * [Gizmo](<http://open.blogs.nytimes.com/2015/12/17/introducing-gizmo/?_r=2>)
    * [Micro](<https://github.com/micro>)
    * [Go kit](<https://github.com/go-kit/kit>)

## Resulting context

The main benefit of a microservice chassis is that it’s faster and easier to keep the dependencies, build logic and cross-cutting concern logic up to date. You simply release a new version of the microservice chassis framework that contains the needed changes, and update each service to the use new version.

One issue is that you need a microservice chassis for each programming language/framework that you want to use. This can be an obstacle to adopting a new programming language or framework.

There are the following related patterns:

  * [Service Template](<https://microservices.io/service-template.html>) \- a template for a service that developers can copy to create a new application. It’s either an alternative to the Microservice Chassis pattern; or it uses a Microservice Chassis and simply contains the code and configuration that doesn’t belong in the chassis
  * [Microservices](<https://microservices.io/microservices.html>) \- this pattern motivates the need for the Microservice Chassis pattern
  * [Self Registration](<https://microservices.io/self-registration.html>) \- the microservice chassis is often responsible for registering the service with the service registry
  * [Client-side discovery](<https://microservices.io/client-side-discovery.html>) \- the microservice chassis is often responsible for client-side service discovery
  * [Circuit Breaker](<https://microservices.io/reliability/circuit-breaker.html>) \- the microservice chassis framework might implement this pattern
  * [Distributed tracing](<https://microservices.io/observability/distributed-tracing.html>) \- the microservice chassis framework might instrument the code
  * [Service Template](<https://microservices.io/service-template.html>) often uses a Microservice Chassis

## See also

  * This excellent [Service Template blog post](<https://blog.thepete.net/blog/2020/09/25/service-templates-service-chassis/>) by [@ph1](<https://twitter.com/ph1>)

## Learn more

Take a look at my [Manning LiveProject](<https://microservices.io/post/patterns/2022/03/15/service-template-chassis-live-project.html>) that teaches you how to develop a service template and microservice chassis.