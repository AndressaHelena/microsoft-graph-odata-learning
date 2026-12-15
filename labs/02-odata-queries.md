# Lab 02: Querying Microsoft Graph with OData

**Level:** Beginner | **Duration:** 15–20 minutes | **Tool:** Microsoft Graph Explorer

In [Lab 01](01-first-graph-query.md), you queried the signed-in user with `/me`. Now you will query a **collection** of users and control which records and properties Microsoft Graph returns.

## Learning objectives

By the end of this lab, you will be able to:

1. Read a collection response using the `value` array.
2. Select fields with `$select` and request a limited number of items with `$top`.
3. Filter users using `$filter` and `startswith()`.
4. Sort results with `$orderby` (`asc` and `desc`).
5. Recognize `$count=true`, HTTP errors, and advanced-query requirements.

## Prerequisites

- Complete [Lab 01](01-first-graph-query.md).
- Sign in to [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer).
- Use a test Microsoft Entra tenant where your account can list users. The `/users` endpoint may require delegated permission such as `User.ReadBasic.All`; your organization may restrict consent.

> **Privacy:** The screenshots in this lab come from a test tenant. Never publish access tokens, credentials, or private tenant data. Your results will differ from the examples.

## Step 1: Retrieve a collection with `$select` and `$top`

Set the HTTP method to **GET** and run:

```http
GET https://graph.microsoft.com/v1.0/users?$select=id,displayName,userPrincipalName&$top=5
```

![Users query and successful HTTP response](../assets/lab-02/01-users-query.png)

### Understand the response

![Expanded users collection JSON response](../assets/lab-02/02-users-response.png)

| Element | Meaning |
| --- | --- |
| `/users` | The Microsoft Entra users collection. |
| `$select=id,displayName,userPrincipalName` | Requests only these user properties (plus any response metadata). |
| `$top=5` | Requests up to five users in the page, not necessarily exactly five. |
| `@odata.context` | Describes the response metadata context. |
| `value` | An array of returned user objects. |
| `id` | Unique identifier of a user object. |
| `displayName` | User's display name. |
| `userPrincipalName` | User principal name (UPN). |

**Observed in the test tenant:** The request returned **200 OK** with **two** users. That is expected even with `$top=5`, because only two matched the available collection in this environment.

## Step 2: Filter records with `$filter`

Run:

```http
GET https://graph.microsoft.com/v1.0/users?$select=id,displayName,userPrincipalName&$filter=startswith(displayName,'Maycon')
```

![Filtered users query and response](../assets/lab-02/03-filter-users.png)

**How it works:**

- `$filter` restricts the records returned.
- `startswith(displayName,'Maycon')` matches display names beginning with `Maycon`.
- `$select` still controls which properties are requested.

**Observed:** **200 OK** and one matching user. In your own tenant, use a prefix that matches an existing display name. A different prefix may return an empty `value` array.

> Graph Explorer may show a *Possible error found in URL* hint near `startswith(...)` even when the request succeeds. Check the actual HTTP status and response before concluding that a query failed.

## Step 3: Sort results with `$orderby`

### Ascending order (A to Z)

```http
GET https://graph.microsoft.com/v1.0/users?$select=id,displayName,userPrincipalName&$orderby=displayName asc
```

![Users sorted by display name ascending](../assets/lab-02/04-orderby-asc.png)

**Observed:** **200 OK**. In the test tenant, `Copilot: Possibilidades Seguras` appeared before the user whose display name starts with `M`.

### Descending order (Z to A)

```http
GET https://graph.microsoft.com/v1.0/users?$select=id,displayName,userPrincipalName&$orderby=displayName desc
```

![Users sorted by display name descending](../assets/lab-02/05-orderby-desc.png)

**Observed:** **200 OK**. The user whose name starts with `M` appeared first, reversing the previous order.

| Expression | Result |
| --- | --- |
| `$orderby=displayName asc` | Ascending order |
| `$orderby=displayName desc` | Descending order |

> Some resources and combinations of query options do not support every sorting expression.

## Step 4: Combine operators and investigate an error

Try a more complex query:

```http
GET https://graph.microsoft.com/v1.0/users?$select=id,displayName,userPrincipalName&$filter=startswith(displayName,'M')&$orderby=displayName asc&$top=5
```

![Combined query returning a 400 error](../assets/lab-02/06-combined-query-error.png)

**Observed:** The test returned **400 Bad Request** with:

```json
{
  "error": {
    "code": "Request_UnsupportedQuery",
    "message": "Sorting not supported for current query."
  }
}
```

This is an important lesson: **a query option can work by itself yet fail in combination with another option**. The error does not by itself prove that `$filter` or `$orderby` is invalid.

### Advanced query capabilities

Some Microsoft Entra directory queries need:

- Request header: `ConsistencyLevel: eventual`
- Query option: `$count=true`

In **Request Headers**, enter the key `ConsistencyLevel` and value `eventual`, then click **Add**. Verify that the header has actually been added. These settings use an indexed query path that can have eventual-consistency behavior.

For this lab, simplify the query to isolate the behavior:

```http
GET https://graph.microsoft.com/v1.0/users?$filter=startswith(displayName,'M')&$orderby=displayName&$count=true
```

![Simplified query returning a successful response](../assets/lab-02/08-advanced-query-success.png)

**Observed:** This simplified request returned **200 OK**, with `@odata.count: 1` and a matching user in `value`.

**Important:** The successful screenshot did not establish whether `ConsistencyLevel: eventual` was actually sent. We also removed `$select` and `$top` while troubleshooting. Therefore, this result **does not prove** which change fixed the earlier 400 error. Do not present the original combined query as validated.

| Response field | Meaning |
| --- | --- |
| `@odata.count` | Count of matching resources reported by the service. |
| `value` | Collection of user objects returned on this page. |
| `@microsoft.graph.tips` | Optional informational message about the response or available properties. |

For more detail, see [Advanced query capabilities on Microsoft Entra ID objects](https://learn.microsoft.com/en-us/graph/aad-advanced-queries).

## Hands-on challenges

1. Query the `/users` collection and return only `id` and `displayName`.
2. Change `$top=5` to `$top=1`. How many objects appear in `value`?
3. Filter users by the beginning of a display name that exists in your tenant.
4. Sort the users ascending, then descending. Compare the first item.
5. Explain the difference between `@odata.count` and the number of objects currently shown in `value`.
6. **Bonus:** Explain why a `400 Request_UnsupportedQuery` response should be investigated rather than automatically treated as a permission error.

<details>
<summary>Show guidance</summary>

1. Use `/users?$select=id,displayName`.
2. `$top=1` requests at most one item in the page.
3. Use `$filter=startswith(displayName,'YourPrefix')`.
4. Use `$orderby=displayName asc` and `$orderby=displayName desc`.
5. `@odata.count` reports the count of matching resources, while `value` contains only the objects returned in the current response page.
6. Check the error message, endpoint support, option combinations, headers, and advanced-query requirements.

</details>

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `401 Unauthorized` | Sign in to Graph Explorer again. |
| `403 Forbidden` | Review delegated permissions and tenant consent policies. |
| `400 Request_UnsupportedQuery` | Check the exact combination of filter and sorting options; consult advanced-query documentation. |
| `Possible error found in URL` | Treat it as an editor hint; inspect the actual HTTP response. |
| Empty `value` array | Check whether the filter matches any records. |
| Fewer than `$top` items | The service may have fewer matching results than the requested limit. |

## Lab complete

You have queried a collection, selected fields, limited results, filtered users, sorted responses, and explored a real advanced-query error.

**Next lab:** Working with SharePoint data through Microsoft Graph.

[Back to the learning path](../README.md) | [Review Lab 01](01-first-graph-query.md)

## References

- [Microsoft Graph query parameters](https://learn.microsoft.com/en-us/graph/query-parameters)
- [List users](https://learn.microsoft.com/en-us/graph/api/user-list)
- [Advanced query capabilities on Microsoft Entra ID objects](https://learn.microsoft.com/en-us/graph/aad-advanced-queries)
