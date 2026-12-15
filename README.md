# Microsoft Graph & OData Learning

**Learn Microsoft Graph by doing.** A practical, beginner-friendly learning journey through REST APIs, OData queries, and Microsoft 365 data using visual guides and browser-based labs.

> Start in your browser with [Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer). No local development environment is required for the first labs.

## Learning path

| Module | Topic | Status |
| --- | --- | --- |
| 01 | REST API and OData fundamentals | [Read](docs/fundamentals.md) |
| 02 | Your first Microsoft Graph request | [Lab 01](labs/01-first-graph-query.md) |
| 03 | Selecting and filtering data | [Lab 02](labs/02-odata-queries.md) |
| 04 | Working with SharePoint data | Planned |
| 05 | Authentication and permissions | Planned |
| 06 | Advanced queries and pagination | Planned |

## Anatomy of a Microsoft Graph query

A Graph request combines the **service URL**, **API version**, **resource**, and optional **OData query parameters**. Graph Explorer sends the request with an access token; Microsoft Graph validates permissions before returning a response.

```mermaid
flowchart TB
    A["1. Microsoft Graph service<br/>graph.microsoft.com"] --> B["2. API version<br/>v1.0"]
    B --> C["3. Resource<br/>/me"]
    C --> D["4. Optional query parameters<br/>$select, $filter, $orderby, $top"]
    D --> E["5. Authentication and authorization<br/>Access token and permissions"]
    E --> F["6. HTTP response<br/>Status code and JSON"]
    classDef root fill:#17365D,color:#ffffff,stroke:#17365D;
    classDef step fill:#E8F1FA,color:#142C47,stroke:#7396B8;
    class A root;
    class B,C,D,E,F step;
```

**Build your first request:**

1. Service: `https://graph.microsoft.com`
2. API version: `/v1.0`
3. Resource: `/me`
4. Select properties: `?$select=id,displayName,mail`

```http
GET https://graph.microsoft.com/v1.0/me?$select=id,displayName,mail
```

> **Important:** Graph Explorer handles the access token for signed-in requests. A browser address-bar URL alone does not provide the required bearer token. The response is generally JSON; query support depends on the resource.

## OData operators reference

Use this visual reference to understand common query options and expressions. **Not every operator or function is supported by every Microsoft Graph resource.**

```mermaid
flowchart TB
    API["Microsoft Graph<br/>OData queries"]
    API --> Q["Query options"]
    API --> C["Comparison operators"]
    API --> F["Functions"]
    API --> P["Pagination"]

    Q --> Q1["$select · choose fields<br/>$filter · restrict results"]
    Q --> Q2["$orderby · sort<br/>$top · limit items"]
    Q --> Q3["$expand · related resources<br/>where supported"]

    C --> C1["eq · ne<br/>equal / not equal"]
    C --> C2["gt · ge<br/>greater / greater or equal"]
    C --> C3["lt · le<br/>less / less or equal"]

    F --> F1["startswith · endswith<br/>contains (where supported)"]
    F --> F2["Logical expressions<br/>and · or · not"]

    P --> P1["$top · requested page size"]
    P --> P2["@odata.nextLink<br/>follow for next page"]

    classDef root fill:#17365D,color:#ffffff,stroke:#17365D;
    classDef group fill:#DCEAF7,color:#172B4D,stroke:#6C92BA;
    classDef item fill:#F5F8FC,color:#172B4D,stroke:#B8C9DA;
    class API root;
    class Q,C,F,P group;
    class Q1,Q2,Q3,C1,C2,C3,F1,F2,P1,P2 item;
```

**Quick example:**

```http
GET https://graph.microsoft.com/v1.0/me?$select=id,displayName,mail
```

`$select` chooses properties; comparison operators such as `eq` belong inside `$filter` expressions. For collections, Graph may return `@odata.nextLink` when more results are available. Some advanced directory queries require additional headers and query settings.

## Start here

1. Open [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer).
2. Sign in with a Microsoft account or work/school account with access to Graph.
3. Follow [Lab 01: Your First Microsoft Graph Query](labs/01-first-graph-query.md).
4. Return to the [fundamentals](docs/fundamentals.md) whenever you need a quick reference.

## 🎓 Learning Challenges: Fork, Practice, Submit

Put your Microsoft Graph knowledge into practice!

Complete hands-on challenges, document your results,
and contribute to this project through GitHub Pull Requests.

### How it works

1. **Fork** this repository.
2. **Practice** the exercises using Microsoft Graph Explorer.
3. **Document** your queries, results, and screenshots.
4. **Submit** your evidence through a Pull Request.
5. **Get feedback** and improve your solution.

### 🏆 Start your first challenge

**[Lab 01: Your First Microsoft Graph Challenge](challenges/lab-01-challenge.md)**

For detailed instructions, see the
[Learning Challenges Guide](challenges/README.md).

> 🔒 Never share access tokens, credentials, or sensitive
> organizational data in your submissions.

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
