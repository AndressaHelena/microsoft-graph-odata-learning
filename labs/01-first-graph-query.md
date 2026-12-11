# Lab 01: Your First Microsoft Graph Query

**Level:** Beginner · **Time:** 10–15 minutes · **Tool:** Web browser + Microsoft Graph Explorer

## Objectives

By the end of this lab, you can:

1. Send a GET request to Microsoft Graph.
2. Identify useful fields in a JSON response.
3. Use `$select` to request only specific properties.

## Prerequisites

- A web browser.
- Access to [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer).
- A Microsoft account or work/school account allowed to sign in to Graph Explorer. Some organizations restrict consent or access.

> Use your own test account if possible. Do not share access tokens or personal data from API responses.

## Step 1: Open Graph Explorer

1. Open [Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer).
2. Sign in.
3. Select the **GET** method and the **v1.0** endpoint.

## Step 2: Run your first request

Enter this request and select **Run query**:

```http
GET https://graph.microsoft.com/v1.0/me
```

**Expected result:** A successful request returns a JSON object describing the signed-in user. The exact fields and values vary by account. If access is denied, review the permissions panel and your organization's sign-in policies.

## Step 3: Request selected properties

Run:

```http
GET https://graph.microsoft.com/v1.0/me?$select=id,displayName,mail
```

**Observe:** Compare the response with Step 2. The response should focus on `id`, `displayName`, and `mail` (a property may be null).

| Part | Meaning |
| --- | --- |
| `GET` | Read a resource |
| `/v1.0/me` | Signed-in user |
| `?` | Start of query options |
| `$select=id,displayName,mail` | Request these properties |

## Step 4: Try it yourself

Change the request to:

```http
GET https://graph.microsoft.com/v1.0/me?$select=displayName,userPrincipalName
```

What changed? Why does the response have fewer properties?

## Knowledge check

1. What does `GET` do?
2. What does `/me` represent?
3. What does `$select` change?
4. Is a successful API request possible without the appropriate permissions?

<details>
<summary>Show answers</summary>

1. It retrieves data.
2. The signed-in user.
3. It chooses which properties are requested in the response.
4. No. The request must be authorized with appropriate permissions.

</details>

## Troubleshooting

| Problem | Try this |
| --- | --- |
| 401 Unauthorized | Sign in again and verify the session. |
| 403 Forbidden | Review permissions and tenant policies. |
| Consent required | Check the permissions tab; an admin may need to approve access. |
| `mail` is `null` | This can be normal for some account configurations. |

## Completed!

You have sent your first Graph request and used `$select` to shape the response. Next, explore querying collections with filters and sorting.

[Back to README](../README.md) · [Review fundamentals](../docs/fundamentals.md)
