# Microservices Patterns Reference

This file adds to `../instructions.md`. The strategies for splitting, the patterns for data
and the anti-patterns stand there and are not repeated here.

**Source:** microservices.io by Chris Richardson

## Decomposition Patterns

| Pattern | Description | Use Case |
|---------|-------------|----------|
| **Self-contained Service** | Answers a synchronous request without waiting for other services | Availability and latency matter |

## Data Management Patterns

| Pattern | Description | Trade-off |
|---------|-------------|-----------|
| **API Composition** | Invoke services, join in memory | Simple queries |
| **Command-side Replica** | Queryable replica for commands | Performance |

## Communication Patterns

| Pattern | Description | Use Case |
|---------|-------------|----------|
| **Remote Procedure Invocation** | Synchronous RPI protocol | Real-time |
| **Messaging** | Asynchronous messaging | Decoupled |
| **Domain-specific Protocol** | Custom protocol | Specialized needs |
| **Idempotent Consumer** | Handle duplicate messages | Reliability |

## Transactional Messaging

| Pattern | Description |
|---------|-------------|
| **Transactional Outbox** | Write to outbox in same transaction |
| **Transaction Log Tailing** | Tail database log for changes |
| **Polling Publisher** | Poll outbox for new messages |

## Service Discovery

| Pattern | Description |
|---------|-------------|
| **Client-Side Discovery** | Client queries registry |
| **Server-Side Discovery** | Router queries registry |
| **Service Registry** | Database of service locations |
| **Self Registration** | Service registers itself |
| **3rd Party Registration** | External registrar |

## Observability Patterns

| Pattern | Description |
|---------|-------------|
| **Log Aggregation** | Centralized logging |
| **Application Metrics** | Instrumented statistics |
| **Audit Logging** | User activity recording |
| **Distributed Tracing** | Request flow tracking |
| **Exception Tracking** | Centralized exception handling |
| **Health Check API** | Service health endpoint |

## Deployment Patterns

| Pattern | Description |
|---------|-------------|
| **Multiple Services per Host** | Shared host |
| **Service per Host** | Dedicated host |
| **Service per VM** | Virtual machine isolation |
| **Service per Container** | Container isolation |
| **Serverless Deployment** | Platform-managed |
| **Service Deployment Platform** | Automated platform |
