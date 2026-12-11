# Module 01: REST API & OData Fundamentals

## Learning goals

- Understand an HTTP GET request.
- Identify the Microsoft Graph service URL, version, and resource.
- Recognize OData query options such as `$select`, `$filter`, `$orderby`, and `$top`.
- Understand that supported options vary by resource and that permissions matter.

## Request anatomy

```http
GET https://graph.microsoft.com/v1.0/me?$select=id,displayName
```

| Component | Purpose |
| --- | --- |
| `GET` | Read data |
| `graph.microsoft.com` | Graph API host |
| `v1.0` | Stable API version |
| `/me` | Signed-in user resource |
| `?` | Starts query options |
| `$select=id,displayName` | Selects specific properties |

## OData quick reference

| Option | Purpose | Example |
| --- | --- | --- |
| `$select` | Choose returned properties | `$select=id,displayName` |
| `$filter` | Restrict matching records | `$filter=startsWith(displayName,'A')` |
| `$orderby` | Sort results | `$orderby=displayName` |
| `$top` | Request a limited number of items | `$top=5` |
| `$expand` | Include supported related resources | Endpoint-dependent |

> The examples illustrate syntax, not universal endpoint support. Some queries require advanced query capabilities or additional permissions.

## Microsoft Graph vs. SharePoint REST

Both use HTTP and support OData-style queries, but they are **different APIs** with different endpoints, permissions, and supported query capabilities. SharePoint REST knowledge is useful background, not a prerequisite for Microsoft Graph.

[Back to README](../README.md)
