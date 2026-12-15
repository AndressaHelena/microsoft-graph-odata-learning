# Lab 01: Your First Microsoft Graph Query

**Level:** Beginner | **Duration:** 10–15 minutes | **Tool:** Browser + Microsoft Graph Explorer

## Learning objectives

By the end of this lab, you will be able to:

1. Sign in to Microsoft Graph Explorer and recognize the permissions prompt.
2. Run a read-only Microsoft Graph request.
3. Identify a successful HTTP response and its JSON properties.
4. Use `$select` to request specific user properties.

## 🎬 Video Tutorial

Prefer learning by watching?

Follow this hands-on video tutorial to execute your first
Microsoft Graph API requests using Graph Explorer.

[![Watch Lab 01 Video](https://img.shields.io/badge/Watch_Video-Guidde-blue?style=for-the-badge)](https://app.guidde.com/share/playbooks/vGECsPd9iedJBu8dF9Xr5N)

**What you'll learn:**
- Execute your first Microsoft Graph API request.
- Understand HTTP 200 OK and JSON responses.
- Retrieve specific properties using OData `$select`.
- Modify queries and compare results.

> This video complements the step-by-step instructions below.

## Prerequisites

- A modern browser and access to [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer).
- A Microsoft account or work/school account permitted to use Graph Explorer.
- Permission to read your own basic profile. Organizational policies may require administrator approval.

> **Privacy:** The screenshots below have personal values covered. Never publish access tokens or identifiable user data from your own responses.

## Step 1: Sign in to Graph Explorer

1. Open [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer).
2. Select **Sign in** and choose your account.
3. Complete the authentication prompts, if required.

![Microsoft account selection with personal information redacted](../assets/lab-01/01-sign-in.png)

### Understand the consent prompt

If a permissions prompt appears, read the requested permissions carefully before accepting. For this lab, do **not** select **Consent on behalf of your organization**. If the option is already selected, clear it before proceeding, where permitted. You may need help from your tenant administrator if consent is restricted.

> **Screenshot note:** The following image records an actual consent screen where the organization-wide checkbox was selected. **Do not copy that selection for this lab.**

![Graph Explorer permissions prompt with account details redacted](../assets/lab-01/02-consent.png)

## Step 2: Explore the interface

Once signed in, locate:

- **GET:** HTTP method used to read data.
- **v1.0:** Stable Microsoft Graph API version.
- **Request URL:** The endpoint you want to query.
- **Run query:** Executes the request.
- **Response preview:** Displays the returned data.

![Signed-in Graph Explorer interface](../assets/lab-01/03-graph-explorer.png)

### Request configuration tabs

The tabs below the request URL help you inspect or configure a request. You do not need to change them for the read-only `GET /me` exercises.

| Tab | What it does | When you might use it |
| --- | --- | --- |
| **Request Body** | Provides the JSON payload sent with requests that accept a body. | Creating an event with `POST /me/events`. A typical `GET /me` request has no body. |
| **Request Headers** | Lets you inspect or add HTTP headers that control request behavior. | Adding `ConsistencyLevel: eventual` for supported advanced directory queries. |
| **Modify Permissions** | Shows relevant Microsoft Graph permissions and helps you review or consent to scopes when permitted. | Troubleshooting a permission-related error. Consent may be restricted by your organization. |
| **Access token** | Lets you inspect the authentication token and its claims or scopes. | Understanding authorization and token expiration. **Never copy or publish the token.** |

### Response tabs

After selecting **Run query**, explore the response area:

| Tab | What it shows |
| --- | --- |
| **Response preview** | The response body, typically JSON, and the returned properties. |
| **Response headers** | HTTP response headers, such as request identifiers and content type, useful for troubleshooting. |
| **Code snippets** | Example code for calling the selected Microsoft Graph endpoint using supported SDKs or languages. |
| **Adaptive cards** | A visual card representation when a supported card is available; not every response has one. |

> **For Lab 01:** Focus on the request URL, **Run query**, HTTP status, and **Response preview**. We will revisit headers, permissions, and request bodies in later labs.



## Step 3: Run your first query

Keep the **GET** method and enter:

```http
GET https://graph.microsoft.com/v1.0/me
```

Click **Run query**.

A successful request returns **200 OK** and a JSON object describing the signed-in user. The exact properties and values depend on the account.

![Successful GET me query with HTTP 200 status](../assets/lab-01/04-first-query.png)

Expand the response preview to inspect the JSON structure:

![Expanded JSON response with personal values redacted](../assets/lab-01/04-first-query-expanded.png)

**What to notice:**

- `@odata.context` provides metadata context.
- `displayName`, `mail`, and `id` are examples of user properties.
- Some properties may be `null`.
- A successful response does not necessarily include every property supported by the resource.

## Step 4: Choose properties with `$select`

Replace the request URL with:

```http
GET https://graph.microsoft.com/v1.0/me?$select=id,displayName,mail
```

Click **Run query** again.

![GET me with select for id displayName and mail](../assets/lab-01/05-select-properties.png)

| Request component | Purpose |
| --- | --- |
| `GET` | Reads data without changing it |
| `/v1.0/me` | Refers to the signed-in user |
| `?` | Starts the query string |
| `$select=id,displayName,mail` | Requests these specific properties |

**Observe:** The JSON response now focuses on the requested fields (plus any service metadata).

## Step 5: Modify the selection

Try a different combination:

```http
GET https://graph.microsoft.com/v1.0/me?$select=displayName,userPrincipalName
```

![GET me with modified select properties](../assets/lab-01/06-modify-select.png)

**Compare the responses:**

- Which fields are present in both results?
- Which fields disappeared?
- Why did changing the URL change the JSON response?

## Knowledge check

1. What does the `GET` method do?
2. What does `/me` represent?
3. What is the purpose of `$select`?
4. Does `$select` update data in Microsoft Graph?
5. Why should you review the permissions prompt before accepting it?

<details>
<summary>Show answers</summary>

1. It retrieves data.
2. The currently signed-in user.
3. It specifies which properties to request in the response.
4. No. These GET requests are read-only.
5. Consent determines what access an application is granted; organization-wide consent is not needed for this beginner lab.

</details>

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `401 Unauthorized` | Sign in again and check the active session. |
| `403 Forbidden` | Review the permissions and organizational policies. |
| Consent blocked | Ask your administrator about Graph Explorer access. |
| `mail` is `null` | This can be normal depending on the account. |
| Unexpected properties | Confirm the exact `$select` expression and API version. |

## Lab complete

You have authenticated in Graph Explorer, executed a successful request, inspected JSON, and used `$select` to control the properties returned.

**Next lab:** Querying collections with `$filter`, `$orderby`, and `$top`.

[Back to the learning path](../README.md) | [Review REST and OData fundamentals](../docs/fundamentals.md)

## References

- [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer)
- [Use query parameters](https://learn.microsoft.com/en-us/graph/query-parameters)
- [Get user](https://learn.microsoft.com/en-us/graph/api/user-get)
