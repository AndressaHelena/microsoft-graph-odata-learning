# Lab 05: Advanced Queries and Pagination

> **Learning path:** Microsoft Graph & OData Learning · **Level:** Beginner to intermediate · **Estimated time:** 30–40 minutes · **Tool:** [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer)

In previous labs, you learned to select properties, filter data, work with SharePoint lists, and understand permissions. This final lab brings those skills together: **sort results, control page size, follow continuation links, count directory objects, and combine query options**.

## Learning objectives

By the end, you will be able to:

- Sort Microsoft Graph results with `$orderby`.
- Request smaller pages using `$top`.
- Recognize and follow `@odata.nextLink` without editing its continuation token.
- Distinguish `/users/$count` from `$count=true`.
- Use `ConsistencyLevel: eventual` for supported advanced directory queries.
- Combine `$select`, `$filter`, `$orderby`, and `$count` safely.

## Prerequisites

- A work or school account signed in to Graph Explorer.
- Permission to read basic user profiles, such as delegated `User.ReadBasic.All`, as allowed by your tenant.
- A tenant with at least two visible users is helpful for the pagination exercise.
- Familiarity with [Lab 02](02-odata-queries.md) and [Lab 04](04-authentication-permissions.md).

> **Privacy:** The examples below use fictional users. Before publishing screenshots, redact real names, email addresses, user IDs, tenant identifiers, and the full `@odata.nextLink` URL (including `$skiptoken`). Never publish access tokens.

## 1. Sort directory users with `$orderby`

In Graph Explorer, run:

```http
GET https://graph.microsoft.com/v1.0/users?$select=id,displayName,mail&$orderby=displayName
```

| Part | Purpose |
|---|---|
| `/users` | Access the directory users collection. |
| `$select=id,displayName,mail` | Return only the requested properties. |
| `$orderby=displayName` | Sort by display name in ascending order. |

A successful response is `200 OK`, with a `value` array. In our test, the names appeared in ascending order.

![Sorted users in Graph Explorer](../assets/lab-05/01-orderby-users.png)

*Figure 1. A successful sorted user query (redact identifying data before publication).*

**Try it:** Change the sort expression to `$orderby=displayName desc`. Compare the order of results.

## 2. Control page size with `$top`

```http
GET https://graph.microsoft.com/v1.0/users?$select=id,displayName,mail&$orderby=displayName&$top=1
```

`$top=1` requests a page containing at most one user. **It does not mean the directory contains only one user.**

A simplified response may look like this:

```json
{
  "@odata.nextLink": "https://graph.microsoft.com/v1.0/users?...continuation...",
  "value": [
    { "id": "example-id", "displayName": "Alex Example", "mail": "alex@example.com" }
  ]
}
```

*Illustrative JSON only; the continuation URL is intentionally shortened and must not be used as an actual request.*

![One user and nextLink](../assets/lab-05/02-top-users.png)

*Figure 2. A single-item page with `@odata.nextLink`.*

## 3. Follow `@odata.nextLink`

When Graph returns `@odata.nextLink`, it provides the **complete URL for the next page**. In Graph Explorer, use **Click here to follow the link**, or send a GET request to that exact URL.

```text
Page 1: one user + @odata.nextLink
                  |
                  v
Page 2: another user; no @odata.nextLink
                  |
                  v
             End of results
```

Our two-user test returned a second user on the next page and no further continuation link.

![Final page in Graph Explorer](../assets/lab-05/03-pagination-next-page.png)

*Figure 3. A subsequent page without `@odata.nextLink`.*

**Key rules:**

1. Treat `$skiptoken` as an opaque value. Do not construct, decode, or modify it.
2. Follow the full `@odata.nextLink` URL exactly as returned.
3. Continue until a response no longer includes `@odata.nextLink`.
4. Do not assume every collection supports the same page size or pagination options.

## 4. Count users with the `$count` segment

First, try:

```http
GET https://graph.microsoft.com/v1.0/users/$count
```

In our test, this returned `400 Bad Request` with `Request_UnsupportedQuery`, because the `ConsistencyLevel: eventual` request header was missing.

![Missing header error](../assets/lab-05/04-count-error.png)

*Figure 4. The advanced-query error explains the missing header.*

### Fix the request

In **Request Headers**, add:

| Header key | Header value |
|---|---|
| `ConsistencyLevel` | `eventual` |

Then rerun the same GET request. In our test, Graph returned `200 OK` and the plain-text value `2`.

![Successful users count](../assets/lab-05/05-users-count.png)

*Figure 5. Raw count response after adding the required header.*

> **Why eventual?** Some advanced Microsoft Entra directory queries use a separate index that can lag behind recent changes. The header opts in to this behavior. Do not add it blindly to unrelated endpoints.

### Two ways to count

| Request | Response shape |
|---|---|
| `GET /users/$count` | A plain-text count, with the required advanced-query header. |
| `GET /users?$count=true` | A collection response that includes `@odata.count` when supported; for advanced directory queries, use the required header. |

`@odata.count` describes the matching collection, **not merely the number of items on the current page**.

## 5. Combine OData operators

Now combine the concepts in one request:

```http
GET https://graph.microsoft.com/v1.0/users?$select=id,displayName,mail&$filter=startswith(displayName,'M')&$orderby=displayName&$count=true
ConsistencyLevel: eventual
```

In Graph Explorer, enter only the **GET URL** in the request field. Set `ConsistencyLevel` to `eventual` separately under **Request Headers**.

| Operator | Purpose |
|---|---|
| `$select` | Choose returned fields. |
| `$filter=startswith(displayName,'M')` | Match names starting with `M`. |
| `$orderby=displayName` | Sort the matches. |
| `$count=true` | Include the total number of matching records. |

Example response (fictional):

```json
{
  "@odata.count": 1,
  "value": [
    {
      "id": "example-id",
      "displayName": "Morgan Example",
      "mail": "morgan@example.com"
    }
  ]
}
```

![Combined query result](../assets/lab-05/06-combined-query.png)

*Figure 6. Combined query. Capture this screenshot only after confirming the response is from the combined query, not an earlier count request.*

**Important verification:** During our final test, the screenshot showed the combined URL but the response panel still displayed `2`, the prior raw count result. That does **not** verify the combined query. Run it again, confirm the `value` array and `@odata.count` are visible, and only then capture Figure 6. Graph Explorer may also display a URL syntax warning while the service still processes a request; use the actual HTTP status and response to validate the result.

## 6. Troubleshooting

| Symptom | Likely explanation | What to check |
|---|---|---|
| `400 Request_UnsupportedQuery` on `/users/$count` | Missing advanced-query header | Add `ConsistencyLevel: eventual`. |
| `403 Forbidden` | Insufficient delegated permissions or consent | Review **Modify Permissions** and tenant policy; do not grant broad access unnecessarily. |
| `value: []` | No matching records | Try a different initial in `startswith`. |
| No `@odata.nextLink` | No additional page is available | This can be normal, especially in a small tenant. |
| No `@odata.count` | Count not requested, unsupported query, or header missing | Check `$count=true`, endpoint support, and required headers. |
| Old result still visible | Query may not have been rerun | Click **Run query** and check the latest response. |

## 7. Practice exercises

1. Sort users by `displayName` descending.
2. Request one user per page and follow all available continuation links.
3. Compare the raw result from `/users/$count` with the `@odata.count` property returned by a supported collection query.
4. Change the combined query filter from `M` to the first letter of a fictional test account available in your tenant.
5. Explain in one sentence why `@odata.nextLink` should be followed rather than reconstructed.

### Knowledge check

<details>
<summary>1. Does `$top=1` limit the entire directory to one user?</summary>

No. It requests a page with at most one returned user.
</details>

<details>
<summary>2. What signals that another page is available?</summary>

The `@odata.nextLink` property in the response.
</details>

<details>
<summary>3. Why did `/users/$count` initially return HTTP 400?</summary>

The request lacked `ConsistencyLevel: eventual`, required for that advanced directory query.
</details>

<details>
<summary>4. What is the difference between `$count=true` and `/users/$count`?</summary>

`$count=true` requests count metadata alongside collection data; `/users/$count` returns a raw count.
</details>

## 8. Challenge: Directory Query Explorer

Create a short report demonstrating:

- One sorted user query.
- One paginated query, including evidence of the next page if available.
- One successful count query with its required header.
- One combined query showing `$filter`, `$orderby`, `$select`, and `$count=true`.
- A short explanation of **least privilege**, **pagination**, and **eventual consistency**.

Use only test-safe data and redact sensitive values. **Do not submit tokens, unredacted user data, or continuation URLs.** Follow the repository's [Learning Challenges guide](../challenges/README.md) for submission instructions, if that guide is present.

## Further reading

- [Microsoft Graph query parameters](https://learn.microsoft.com/en-us/graph/query-parameters)
- [Paging Microsoft Graph data](https://learn.microsoft.com/en-us/graph/paging)
- [Advanced query capabilities on Microsoft Entra ID objects](https://learn.microsoft.com/en-us/graph/aad-advanced-queries)
- [List users](https://learn.microsoft.com/en-us/graph/api/user-list?view=graph-rest-1.0)

---

[← Lab 04: Authentication and permissions](04-authentication-permissions.md) · [Back to learning path](../README.md)
