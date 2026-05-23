---
title: "Pattern: API Composition"
source: "https://microservices.io/patterns/data/api-composition.html"
category: "Data"
site: "microservices.io"
---

# Pattern: API Composition

## Context

You have applied the [Microservices architecture pattern](<https://microservices.io/microservices.html>) and the [Database per service pattern](<https://microservices.io/database-per-service.html>). As a result, it is no longer straightforward to implement queries that join data from multiple services.

## Problem

How to implement queries in a microservice architecture?

## Solution

Implement a query by defining an _API Composer_ , which invoking the services that own the data and performs an in-memory join of the results.

## Example

An [API Gateway](<https://microservices.io/apigateway.html>) often does API composition.

## Resulting context

This pattern has the following benefits:

  * It a simple way to query data in a microservice architecture

This pattern has the following drawbacks:

  * Some queries would result in inefficient, in-memory joins of large datasets.

## Related patterns

  * The [Database per Service pattern](<https://microservices.io/database-per-service.html>) creates the need for this pattern
  * The [CQRS pattern](<https://microservices.io/cqrs.html>) is an alternative solution

## See also

## Learn more

  * My book [Microservices patterns](<https://microservices.io/book>) describes this pattern in a lot more detail
  * Take a look at my [self-paced, online bootcamp](<https://chrisrichardson.net/virtual-bootcamp-distributed-data-management.html>) that teaches you how to use the Saga, API Composition, and CQRS patterns to design operations that span multiple services.