# API Documentation Best Practices

The structure of an OpenAPI file stands in `api-deep-dive.md`.

## Practices

| Practice | Description |
|----------|-------------|
| **Document the version** | Say which strategy is used and which version is current |
| **Document errors** | Include all error responses |
| **Provide examples** | Request and response examples |
| **Use descriptive names** | Clear endpoint naming |
| **Document auth** | Security requirements |
| **Rate limiting** | Document limits |

## Documentation as Code

### Tools

Check that a tool is still maintained and supports the OpenAPI version in use.

| Tool | Description |
|------|-------------|
| **OpenAPI Generator** | Generate client SDKs |
| **Redocly** | API documentation pages and linting |
| **Swagger UI** | Interactive API explorer |
| **Stoplight** | API design platform |
| **Postman** | API development |

### Automation

Build the pages from the contract in the CI pipeline of the project, with the tool that
the project already uses. Fail the build when the contract does not pass the linter, and
publish the pages together with the release that they describe.

## Documentation Quality Checklist

- [ ] All endpoints documented
- [ ] All parameters described
- [ ] All responses documented
- [ ] Error responses included
- [ ] Examples provided
- [ ] Authentication documented
- [ ] Rate limits documented
- [ ] Versioning documented
