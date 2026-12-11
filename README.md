# Microsoft Graph & OData Learning

**Learn Microsoft Graph by doing.** A practical, beginner-friendly learning journey through REST APIs, OData queries, and Microsoft 365 data using visual guides and browser-based labs.

> Start in your browser with [Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer). No local development environment is required for the first labs.

## Learning path

| Module | Topic | Status |
| --- | --- | --- |
| 01 | REST API and OData fundamentals | [Read](docs/fundamentals.md) |
| 02 | Your first Microsoft Graph request | [Lab 01](labs/01-first-graph-query.md) |
| 03 | Selecting and filtering data | Planned |
| 04 | Working with SharePoint data | Planned |
| 05 | Authentication and permissions | Planned |
| 06 | Advanced queries and pagination | Planned |

## How a Microsoft Graph request works

```mermaid
flowchart TB
    A["1. Microsoft Graph endpoint"] --> B["2. API version: v1.0"]
    B --> C["3. Resource: /me"]
    C --> D["4. Optional OData options: $select, $filter, $top"]
    D --> E["5. Permission check and response"]
    classDef root fill:#17365D,color:#fff,stroke:#17365D;
    classDef step fill:#E8F1FA,color:#142C47,stroke:#7396B8;
    class A root;
    class B,C,D,E step;
```

**Example request:**

```http
GET https://graph.microsoft.com/v1.0/me?$select=id,displayName,mail
```

- `https://graph.microsoft.com`: Microsoft Graph service
- `/v1.0`: Stable API version
- `/me`: Signed-in user resource
- `$select`: Properties to return

> Query options vary by resource. Not every Microsoft Graph endpoint supports every OData operator. Authentication and appropriate permissions are required; Graph Explorer helps you test requests interactively.

## Start here

1. Open [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer).
2. Sign in with a Microsoft account or work/school account with access to Graph.
3. Follow [Lab 01: Your First Microsoft Graph Query](labs/01-first-graph-query.md).
4. Return to the [fundamentals](docs/fundamentals.md) whenever you need a quick reference.

## Repository structure

```text
microsoft-graph-odata-learning/
├── README.md
├── LICENSE                  # Keep your existing license
├── docs/
│   └── fundamentals.md
└── labs/
    └── 01-first-graph-query.md
```

## What's next?

Upcoming labs will introduce `$filter`, `$orderby`, pagination, SharePoint lists, and authentication concepts with clear explanations and practical examples.

## References

- [Microsoft Graph overview](https://learn.microsoft.com/en-us/graph/overview)
- [Use query parameters](https://learn.microsoft.com/en-us/graph/query-parameters)
- [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer)

## Contributing

Feedback, corrections, and new lab ideas are welcome through GitHub issues and pull requests.

## Disclaimer

This is an independent community learning resource and is not official Microsoft documentation.
