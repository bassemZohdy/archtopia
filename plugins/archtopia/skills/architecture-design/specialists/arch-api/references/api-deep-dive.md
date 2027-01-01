# API Design Deep Dive

This file adds to `../instructions.md`. Resource names, methods, status codes, pagination,
versioning and the error format stand there and are not repeated here. Practices for API
documents stand in `api-documentation.md`.

**Source:** OpenAPI, Richardson Maturity Model, GraphQL and gRPC practice

## Richardson Maturity Model

| Level | Characteristics |
|-------|-----------------|
| **Level 0** | Single URI, single method; HTTP as transport |
| **Level 1** | Multiple URIs (resources) |
| **Level 2** | HTTP methods (GET, POST, PUT, DELETE) |
| **Level 3** | HATEOAS (hypermedia links) |

## Protocol evidence

Use [HTTP semantics (RFC 9110)](https://www.rfc-editor.org/rfc/rfc9110.html)
and [PATCH semantics (RFC 5789)](https://www.rfc-editor.org/rfc/rfc5789.html).
Idempotence concerns intended server effects, not identical response codes; a
particular POST/PATCH operation may define safe retry behavior explicitly.

## OpenAPI Structure

This example targets 3.1-compatible tooling. OpenAPI 3.2 is a
compatible feature release that adds, for example, hierarchical tags, streaming
media types and additional HTTP methods; adopt it only after the generators,
linters, gateways and documentation tools in the toolchain support it. Select a
supported edition from the [OpenAPI publication catalog](https://spec.openapis.org/oas/);
do not confuse the contract format version with the API's own release version.

```yaml
openapi: 3.1.0
info:
  title: API Title
  version: 1.0.0
paths:
  /resource/{id}:
    get:
      summary: Get resource
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
      responses:
        '200':
          description: Success
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Resource'
components:
  schemas:
    Resource:
      type: object
      properties:
        id:
          type: string
        name:
          type: string
```

## GraphQL

| Practice | Description |
|----------|-------------|
| **Schema-first** | Design schema before implementation |
| **Queries and mutations** | Queries read data, mutations change it |
| **Subscriptions** | Real-time updates |
| **Error handling** | GraphQL error format |

## Versioning by query parameter

`/users?version=1` is simple, but it mixes the version with the filters. Assess client
and cache compatibility for every strategy, also for a version in the path.
