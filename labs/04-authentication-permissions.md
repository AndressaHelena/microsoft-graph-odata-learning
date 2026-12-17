# Lab 04: Authentication & Permissions in Microsoft Graph

**Level:** Beginner / Intermediate | **Duration:** 20–25 minutes | **Tool:** Microsoft Graph Explorer | **Mode:** Read-only

In [Lab 03](03-sharepoint-data.md), you encountered `403 Forbidden` before granting the appropriate SharePoint read permission. This lab explains *why* that happened and how to inspect permissions safely in Microsoft Graph Explorer.

## Learning objectives

By the end of this lab, you will be able to:

1. Explain authentication, authorization, and consent.
2. Distinguish delegated permissions from application permissions.
3. Compare the scopes required for `/me`, `/users`, and `/sites/root`.
4. Apply the principle of least privilege.
5. Distinguish `401 Unauthorized` from `403 Forbidden`.
6. Recognize why access tokens must be protected.

## Prerequisites

- Complete [Lab 01](01-first-graph-query.md) and [Lab 03](03-sharepoint-data.md), or be familiar with Graph Explorer.
- Sign in to [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer) using an account authorized to access your test tenant.
- Have read access to your own profile. Other queries depend on the scopes and access granted in your environment.

> **Safety:** This lab does not require revoking permissions, granting administrator consent, changing tenant settings, or exposing an access token. Only inspect permissions already available to your session.

## 1. Authentication, authorization, and consent

These concepts are related, but not interchangeable.

| Concept | Question it answers | Microsoft Graph example |
| --- | --- | --- |
| **Authentication** | Who is making the request? | Signing in to Graph Explorer and obtaining an OAuth 2.0 token. |
| **Authorization** | Is the request allowed? | Microsoft Graph evaluates permissions and effective access to a resource. |
| **Consent** | Which permissions may the application request? | Approving `Sites.Read.All` for Graph Explorer, when permitted. |

```mermaid
flowchart LR
    A["Sign in<br/>Authentication"] --> B["Access token<br/>Delegated scopes"]
    B --> C["Microsoft Graph<br/>Authorization checks"]
    C --> D["Allowed<br/>HTTP 200 + JSON"]
    C --> E["Denied<br/>HTTP 403"]
    classDef primary fill:#17365D,color:#ffffff,stroke:#17365D;
    classDef neutral fill:#E8F1FA,color:#142C47,stroke:#7396B8;
    class A primary;
    class B,C,D,E neutral;
```

A valid token alone does **not** guarantee that every Graph endpoint can be accessed. The application needs suitable permissions, and delegated requests are also limited by the signed-in user's access.

### Delegated versus application permissions

- **Delegated permissions** are used when an application acts on behalf of a signed-in user. Graph Explorer uses this model for the exercises in this learning path.
- **Application permissions** allow an application to act without a signed-in user, typically in background services. They require a different authorization flow and generally administrator consent.

> This lab focuses on **delegated permissions**. We will not create an app registration or use client secrets.

## 2. Inspect permissions for your own profile

In Graph Explorer, select **GET** and **v1.0**, then run:

```http
GET https://graph.microsoft.com/v1.0/me
```

Open the **Modify Permissions** tab.

![Graph Explorer showing User.Read for the signed-in user](../assets/lab-04/01-delegated-permissions.png)

**Observed in the test tenant:** `User.Read` was already granted, indicated by the disabled **Unconsent** control. This is a least-privileged delegated permission for reading the signed-in user's basic profile.

**Questions to consider:**

- Why does `/me` need a user identity?
- Why would `Directory.Read.All` be unnecessarily broad for this request?
- Why are other permissions listed as alternatives rather than all being required?

> The permissions list may contain broader scopes. **Do not click Consent** just to complete this lab.

## 3. Compare permissions for a collection of users

Change the request to:

```http
GET https://graph.microsoft.com/v1.0/users?$select=id,displayName
```

Open **Modify Permissions** again.

![Graph Explorer showing User.ReadBasic.All for the users collection](../assets/lab-04/02-users-permissions.png)

**Observed:** The test environment displayed `User.ReadBasic.All` as already granted. This scope allows an application to read basic properties of other users on behalf of the signed-in user.

Compare the endpoints:

| Endpoint | Least-privileged delegated scope for this scenario | Purpose |
| --- | --- | --- |
| `GET /me` | `User.Read` | Read your own profile. |
| `GET /users?$select=id,displayName` | `User.ReadBasic.All` | List basic user profile properties. |

The exact list of alternative permissions in Graph Explorer can change, and tenant policies may restrict access even when a scope is present.

## 4. Inspect SharePoint read permissions

Run:

```http
GET https://graph.microsoft.com/v1.0/sites/root
```

Open **Modify Permissions**.

![Graph Explorer showing Sites.Read.All granted and Sites.ReadWrite.All not granted](../assets/lab-04/03-sites-permissions.png)

**Observed:** The query returned **200 OK** with `Sites.Read.All` already granted. `Sites.ReadWrite.All` was not granted.

This illustrates **least privilege**:

- `Sites.Read.All`: delegated read access to SharePoint content within the signed-in user's effective access.
- `Sites.ReadWrite.All`: a broader scope that allows modifying SharePoint content and is **not needed** for this read-only request.

Do not request write permissions simply because they appear as an alternative.

### Permission comparison

| Resource | Request | Appropriate delegated scope |
| --- | --- | --- |
| Your profile | `GET /me` | `User.Read` |
| Basic directory profiles | `GET /users?$select=id,displayName` | `User.ReadBasic.All` |
| SharePoint root site | `GET /sites/root` | `Sites.Read.All` |

> **Important:** A granted scope is necessary but may not be sufficient. Effective user permissions, resource availability, and organizational policy also affect the outcome.

## 5. Understand HTTP 401 and 403

| Status | Typical meaning | What to check |
| --- | --- | --- |
| `401 Unauthorized` | Authentication is missing, expired, or invalid. | Sign-in state, token audience, token expiry. |
| `403 Forbidden` | The request is authenticated but not permitted. | Delegated scopes, consent, user access, tenant policy. |

In Lab 03, the first `/sites/root` request returned `403 Forbidden`. After the appropriate read permission was consented to, the same endpoint returned `200 OK`.

**Troubleshooting sequence:**

1. Verify that Graph Explorer shows your intended signed-in tenant.
2. Check the endpoint and HTTP method.
3. Review **Modify Permissions** for the least-privileged required scope.
4. Check whether your account has access to the resource.
5. If consent is restricted, contact the tenant administrator instead of requesting broader access.

## 6. Understand access tokens without exposing them

Graph Explorer uses an OAuth 2.0 access token when sending authenticated requests. Many Microsoft identity platform access tokens are JWTs containing claims such as:

| Claim | Meaning |
| --- | --- |
| `aud` | Intended API audience. |
| `iss` | Token issuer. |
| `exp` | Expiration time (Unix timestamp). |
| `scp` | Space-separated delegated permission scopes, when present. |
| `tid` | Tenant identifier. |

**Conceptual example only (not a real token):**

```json
{
  "aud": "<Microsoft Graph audience>",
  "iss": "<trusted issuer>",
  "exp": 1234567890,
  "scp": "User.Read Sites.Read.All",
  "tid": "<tenant identifier>"
}
```

This is **illustrative data**. Claim sets vary by token type and identity flow. A token is a credential, not a screenshot-friendly teaching artifact.

**Security rules:**

- Never publish a real access token in GitHub, screenshots, videos, issues, or Pull Requests.
- Do not paste real tokens into untrusted tools or include them in URLs that might be shared or logged.
- If a token is accidentally exposed, end the session and follow your organization's token/session revocation procedures.
- For this lab, inspect **Modify Permissions** instead of copying or decoding your live token.

## Hands-on challenges

1. Explain the difference between authentication and authorization in your own words.
2. Open `/me` and identify its least-privileged delegated permission.
3. Compare `/me` with `/users?$select=id,displayName` and explain why their scopes differ.
4. Open `/sites/root` and identify a read permission and a broader write permission.
5. Explain why a `403 Forbidden` response is not the same as a `401 Unauthorized` response.
6. **Bonus:** Describe what you would do if Graph Explorer displayed a permission that requires administrator consent.

<details>
<summary>Show suggested answers</summary>

1. Authentication establishes identity; authorization decides whether a request is allowed.
2. `User.Read`.
3. `/users` accesses a collection of directory users, so it requires a broader delegated scope such as `User.ReadBasic.All`.
4. `Sites.Read.All` is appropriate for reading; `Sites.ReadWrite.All` is broader and unnecessary here.
5. `401` generally indicates an authentication problem; `403` indicates insufficient authorization or blocked access.
6. Ask the tenant administrator or use an authorized test environment. Do not bypass organizational policy.

</details>

## Troubleshooting

| Symptom | Suggested action |
| --- | --- |
| No signed-in account | Sign in to Graph Explorer before checking permissions. |
| `401 Unauthorized` | Check sign-in and session validity. |
| `403 Forbidden` | Review scopes, consent, and effective user access. |
| Consent button unavailable | Check organizational consent policies; administrator approval may be required. |
| A broader scope is listed | Prefer the least-privileged permission that supports the endpoint. |
| A token viewer fails | Continue with the permissions tab; decoding a real token is not required. |

## Lab complete

You have compared delegated scopes for three Microsoft Graph resources and learned how to reason about consent, least privilege, and authorization failures without exposing credentials.

**Next lab:** Advanced queries and pagination.

[Back to the learning path](../README.md) | [Review Lab 03](03-sharepoint-data.md)

## References

- [Microsoft Graph permissions overview](https://learn.microsoft.com/en-us/graph/permissions-overview)
- [Microsoft Graph permissions reference](https://learn.microsoft.com/en-us/graph/permissions-reference)
- [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer)
- [Microsoft identity platform access tokens](https://learn.microsoft.com/en-us/entra/identity-platform/access-tokens)
