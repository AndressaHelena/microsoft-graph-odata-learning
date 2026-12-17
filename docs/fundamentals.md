# Module 01: REST API & OData Fundamentals

**Level:** Beginner · **Time:** 15–20 minutes · **Tools:** Browser and Microsoft Graph Explorer

Before running your first query, it helps to understand what a REST request is, how Microsoft Graph identifies resources, and why OData query options matter. This module is a short conceptual foundation for the hands-on labs.

## Learning objectives

By the end of this module, you should be able to:

- Explain the roles of an API, HTTP, REST, and JSON.
- Read the structure of a Microsoft Graph URL.
- Distinguish an individual resource (`/me`) from a collection (`/users`).
- Recognize common OData query options and comparison operators.
- Explain why authentication, permissions, and endpoint-specific support matter.

## 1. From an application to Microsoft 365 data

Microsoft Graph is a unified API for accessing supported Microsoft 365 and Microsoft Entra resources. Instead of interacting directly with each service's user interface, an application sends HTTP requests to a Graph endpoint.

```mermaid
flowchart LR
    A["Client<br/>Graph Explorer or an app"] -->|"HTTP request + access token"| B["Microsoft Graph API"]
    B --> C["Microsoft 365 / Entra resources"]
    C --> B
    B -->|"HTTP status + JSON"| A
    classDef blue fill:#E8F1FA,color:#142C47,stroke:#7396B8;
    class A,B,C blue;
```

**Key concepts:**

| Concept | Plain-language meaning | Example |
| --- | --- | --- |
| API | A defined way for software to request capabilities or data | Microsoft Graph |
| HTTP | The protocol used to send requests and receive responses | `GET`, `POST`, `PATCH`, `DELETE` |
| REST | A resource-oriented approach to designing APIs | `/v1.0/me` |
| JSON | A structured text format often used in API responses | `{"displayName":"Example User"}` |
| OData | A query convention supported by many Microsoft Graph endpoints | `$select`, `$filter`, `$orderby` |

## 2. Understand HTTP requests and responses

A request typically includes an HTTP method, URL, headers, and sometimes a body.

| Method | Typical purpose | Example |
| --- | --- | --- |
| `GET` | Read information | `GET /me` |
| `POST` | Create a resource or perform an action | `POST /me/events` |
| `PATCH` | Update selected properties | `PATCH /me` (where supported and authorized) |
| `DELETE` | Remove a resource | `DELETE /me/events/{event-id}` |

> **For this learning path:** The first labs use read-only `GET` requests. Later modules can introduce changes to data in a dedicated test environment.

### Common HTTP response codes

| Code | Meaning | What to check |
| --- | --- | --- |
| `200 OK` | Request succeeded | Inspect the JSON response. |
| `400 Bad Request` | The service could not process the request | Check syntax and supported query options. |
| `401 Unauthorized` | Authentication is missing or invalid | Check sign-in and access token. |
| `403 Forbidden` | Access is not allowed | Check delegated permissions, consent, and user access. |
| `404 Not Found` | The requested resource was not found | Check the resource path and ID. |
| `429 Too Many Requests` | Request rate was limited | Respect `Retry-After` and retry later. |

A successful collection request can return `200 OK` with an empty array. That is different from a failed request.

## 3. Anatomy of a Microsoft Graph request

```http
GET https://graph.microsoft.com/v1.0/me?$select=id,displayName
```

```mermaid
flowchart TB
    A["HTTP method: GET"] --> B["Service: graph.microsoft.com"]
    B --> C["API version: v1.0"]
    C --> D["Resource: /me"]
    D --> E["Query option: $select=id,displayName"]
    E --> F["Response: status + JSON"]
    classDef main fill:#17365D,color:#fff,stroke:#17365D;
    classDef step fill:#E8F1FA,color:#142C47,stroke:#7396B8;
    class A main;
    class B,C,D,E,F step;
```

- `https://graph.microsoft.com` identifies the Graph service.
- `/v1.0` selects the stable API version.
- `/me` identifies the signed-in user resource.
- `?` begins the query string.
- `$select=id,displayName` requests specific properties.

**Resource versus collection:** `/me` returns one user resource, while `/users` returns a collection represented by a `value` array. The `/users` endpoint typically requires broader permissions than `/me`.

## 4. OData query options: shape the result

| Option | What it changes | Example |
| --- | --- | --- |
| `$select` | Which properties are returned | `/me?$select=id,displayName` |
| `$filter` | Which collection items match | `/users?$filter=startswith(displayName,'A')` |
| `$orderby` | The sort order | `/users?$orderby=displayName desc` |
| `$top` | Requested page size | `/users?$top=5` |
| `$expand` | Supported related data included in a response | `/sites/root/lists/{list-id}/items?$expand=fields` |
| `$count` | Count information, where supported | `/users?$count=true` |

The **query option** starts with `$`, but comparison operators inside a filter do not:

| Operator | Meaning | Example filter expression |
| --- | --- | --- |
| `eq` | Equal | `accountEnabled eq true` |
| `ne` | Not equal | `accountEnabled ne false` |
| `gt` / `ge` | Greater than / greater than or equal | `createdDateTime gt 2026-01-01T00:00:00Z` |
| `lt` / `le` | Less than / less than or equal | `createdDateTime lt 2027-01-01T00:00:00Z` |
| `and` / `or` | Combine conditions | `accountEnabled eq true and startswith(displayName,'A')` |

> **Important:** These examples illustrate OData syntax, not universal support. Microsoft Graph query support varies by endpoint and property. Some directory queries require `ConsistencyLevel: eventual` and `$count=true`. Always check the endpoint documentation.

## 5. Read a JSON response

For a single user, a simplified *illustrative* response could look like:

```json
{
  "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#users(id,displayName)/$entity",
  "id": "example-user-id",
  "displayName": "Example User"
}
```

For a collection, notice the `value` array:

```json
{
  "value": [
    { "displayName": "Example User A" },
    { "displayName": "Example User B" }
  ]
}
```

These are **illustrative JSON examples**, not actual Graph Explorer responses. Real responses can include additional metadata and properties.

## 6. Authentication and permissions

Microsoft Graph generally requires an OAuth 2.0 access token. Graph Explorer helps you sign in, request permitted scopes, and send authenticated requests.

- **Authentication:** Who is making the request?
- **Authorization:** What is that user or application allowed to access?
- **Delegated permission:** The application acts on behalf of a signed-in user, subject to their effective access.
- **Consent:** Approval for an application to request specified permissions.

For example, `GET /me` typically uses `User.Read`, while reading SharePoint sites may require `Sites.Read.All`. Always prefer the least privileged permission that meets the scenario.

> Never copy access tokens into screenshots, repositories, issues, or Pull Requests.

## 7. Microsoft Graph versus SharePoint REST

Both APIs use HTTP and support OData-style queries, but they are **not interchangeable**.

| | Microsoft Graph | SharePoint REST API |
| --- | --- | --- |
| Typical host | `graph.microsoft.com` | `<tenant>.sharepoint.com` |
| Example endpoint | `/v1.0/sites/root` | `/_api/web` |
| Scope | Multiple supported Microsoft 365 services | SharePoint-specific resources |
| Query behavior | Varies by Graph resource | Varies by SharePoint REST endpoint |

Understanding SharePoint REST can help you recognize familiar query concepts, but it is **not a prerequisite** for Microsoft Graph.

## Knowledge check

1. What is the difference between `/me` and `/users`?
2. What does `$select` change?
3. What does a `403 Forbidden` response suggest?
4. Why can `200 OK` still return an empty `value` array?
5. Why should you not assume every endpoint supports the same OData options?

<details>
<summary>Show suggested answers</summary>

1. `/me` targets the signed-in user; `/users` targets a collection of users.
2. It requests specific properties.
3. The request is not authorized; check permissions, consent, and effective user access.
4. The request succeeded but there were no matching or accessible items in that page.
5. Query support is resource- and property-specific, and some combinations need advanced query capabilities.

</details>

## Next step

You are ready for **[Lab 01: Your First Microsoft Graph Query](../labs/01-first-graph-query.md)**. You will execute `GET /me` in Graph Explorer and experiment with `$select`.

[Back to the learning path](../README.md)

## References

- [Microsoft Graph overview](https://learn.microsoft.com/en-us/graph/overview)
- [Customize Microsoft Graph responses with query parameters](https://learn.microsoft.com/en-us/graph/query-parameters)
- [Advanced query capabilities on Microsoft Entra ID objects](https://learn.microsoft.com/en-us/graph/aad-advanced-queries)
- [Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer)
