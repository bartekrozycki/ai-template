---
title: "Pattern: Transaction log tailing"
source: "https://microservices.io/patterns/data/transaction-log-tailing.html"
category: "Data"
site: "microservices.io"
---

# Pattern: Transaction log tailing

## Context

You have applied the [Transactional Outbox](<https://microservices.io/transactional-outbox.html>) pattern.

## Problem

How to publish messages/events into the _outbox_ in the database to the message broker?

## Forces

## Solution

Tail the database transaction log and publish each message/event inserted into the _outbox_ to the message broker.

The mechanism for trailing the transaction log depends on the database:

  * MySQL binlog
  * Postgres WAL
  * AWS DynamoDB table streams

## Example

  * [Eventuate Tram framework](<https://github.com/eventuate-tram/eventuate-tram-core>) implements transaction log tailing.

## Resulting context

This pattern has the following benefits:

  * No 2PC
  * Guaranteed to be accurate

This pattern has the following drawbacks:

  * Relatively obscure although becoming increasing common
  * Requires database specific solutions
  * Tricky to avoid duplicate publishing

## Related patterns

  * The [Transactional Outbox](<https://microservices.io/transactional-outbox.html>) pattern creates the need for this pattern
  * The [Polling publisher](<https://microservices.io/polling-publisher.html>) pattern is an alternative solution

## Learn more

  * My book [Microservices patterns](<https://microservices.io/book>) describes this pattern in a lot more detail.
  * The [Eventuate Tram framework](<https://github.com/eventuate-tram/eventuate-tram-core>) implements this pattern