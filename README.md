# Microsoft Graph & OData Learning

**Learn Microsoft Graph by doing.** A practical, beginner-friendly learning journey through REST APIs, OData queries, and Microsoft 365 data using visual guides and browser-based labs.

> Start in your browser with [Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer). No local development environment is required for the first labs.

## Learning path

Follow each lab at your own pace. Once you finish, you can submit an optional challenge through a Pull Request.

| Module | Topic | Learning material | Challenge |
| --- | --- | --- | --- |
| 01 | REST API and OData fundamentals | [Read](docs/fundamentals.md) | — |
| 02 | Your first Microsoft Graph request | [Lab 01](labs/01-first-graph-query.md) | [Challenge 01](challenges/lab-01-challenge.md) |
| 03 | Selecting and filtering data | [Lab 02](labs/02-odata-queries.md) | [Challenge 02](challenges/lab-02-challenge.md) |
| 04 | Working with SharePoint data | [Lab 03](labs/03-sharepoint-data.md) | [Challenge 03](challenges/lab-03-challenge.md) |
| 05 | Authentication and permissions | [Lab 04](labs/04-authentication-permissions.md) | [Challenge 04](challenges/lab-04-challenge.md) |
| 06 | Advanced queries and pagination | [Lab 05](labs/05-advanced-queries-pagination.md) | [Challenge 05](challenges/lab-05-challenge.md) |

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

## Repository structure

```text
microsoft-graph-odata-learning/
├── .github/
│   ├── PULL_REQUEST_TEMPLATE/
│   └── workflows/
├── assets/
│   ├── lab-01/
│   ├── lab-02/
│   ├── lab-03/
│   ├── lab-04/
│   └── lab-05/
├── challenges/
│   ├── README.md
│   ├── lab-01-challenge.md
│   ├── lab-02-challenge.md
│   ├── lab-03-challenge.md
│   ├── lab-04-challenge.md
│   └── lab-05-challenge.md
├── docs/
│   └── fundamentals.md
├── labs/
│   ├── 01-first-graph-query.md
│   ├── 02-odata-queries.md
│   ├── 03-sharepoint-data.md
│   ├── 04-authentication-permissions.md
│   └── 05-advanced-queries-pagination.md
├── scripts/
│   └── validate_pr.py
├── submissions/
│   └── README.md
├── LICENSE
└── README.md
```

## 🎓 Learning challenges

**Learn → Practice → Demonstrate.** Challenges are optional extensions of the labs, linked directly in the **Learning path** table above.

**Fork → Complete the lab → Document your evidence → Open a Pull Request.**

Read the [Learning Challenges Guide](challenges/README.md) for submission requirements. Pull Requests are checked automatically for the expected structure and reviewed before merging.

> 🔒 Never include access tokens, credentials, or sensitive personal or organizational data in submissions.

## What's next?

The initial learning path is complete: five labs and five optional challenges. Continue by completing challenges and submitting evidence through Pull Requests.

## References

- [Microsoft Graph overview](https://learn.microsoft.com/en-us/graph/overview)
- [Use query parameters](https://learn.microsoft.com/en-us/graph/query-parameters)
- [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer)

## Contributing

Feedback, corrections, and new lab ideas are welcome through GitHub issues and pull requests.

## Disclaimer

This is an independent community learning resource and is not official Microsoft documentation.
