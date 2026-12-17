# Lab 03: Working with SharePoint Data Using Microsoft Graph

**Level:** Beginner | **Duration:** 20–25 minutes | **Tool:** Microsoft Graph Explorer

In [Lab 02](02-odata-queries.md), you queried Microsoft Entra users using OData. In this lab, you will discover a SharePoint site, list its lists, and retrieve list items and their column values with Microsoft Graph.

## Learning objectives

By the end of this lab, you will be able to:

1. Retrieve a SharePoint site through Microsoft Graph.
2. Recognize permission errors and grant the appropriate delegated scope when authorized.
3. Discover lists and identify their IDs.
4. Retrieve list items and distinguish an empty collection from an error.
5. Use `$expand=fields` to retrieve SharePoint column values.

## Prerequisites

- Complete [Lab 01](01-first-graph-query.md) and [Lab 02](02-odata-queries.md).
- Sign in to [Microsoft Graph Explorer](https://developer.microsoft.com/en-us/graph/graph-explorer) with a work or school account.
- Access to a SharePoint Online site with lists. The examples use the **tenant root site**; your tenant may have different lists or an empty root site.
- Delegated permission **`Sites.Read.All`** for the Graph Explorer application, subject to your organization's consent policy.

> **Safety:** Use a test site and authorized data. Never publish access tokens, confidential documents, or personal information from a production tenant. The screenshots referenced below should be reviewed before publishing.

## Step 1: Query the root SharePoint site

In Graph Explorer, select **GET**, choose **v1.0**, and execute:

```http
GET https://graph.microsoft.com/v1.0/sites/root
```

### Understand the permission error

On the first attempt, the lab environment returned **403 Forbidden**. In **Modify Permissions**, Graph Explorer displayed `Sites.Read.All` as a relevant read permission.

![Graph Explorer permission error and Sites.Read.All consent option](../assets/lab-03/01-sites-permission-error.png)

1. Open **Modify Permissions**.
2. Review **`Sites.Read.All`** and select **Consent** if your organization permits it.
3. Complete the consent prompt. Do not select organization-wide consent for this lab.
4. Run the query again.

`Sites.Read.All` grants the app delegated read access to SharePoint content within the signed-in user's effective access. It does not grant write access. If consent is blocked, ask an administrator rather than requesting broader permissions.

### Inspect the successful response

![Successful root SharePoint site query](../assets/lab-03/02-sharepoint-root-site.png)

**Observed:** `200 OK`. The response described the tenant's root SharePoint site.

| Property | Meaning |
| --- | --- |
| `id` | Microsoft Graph site identifier, typically including the hostname and GUID components. |
| `webUrl` | Browser URL for the SharePoint site. |
| `displayName` | Site display name. |
| `createdDateTime` | Site creation timestamp. |
| `lastModifiedDateTime` | Last modification timestamp reported by the service. |
| `siteCollection` | Information about the site collection. |

> The Graph Explorer hint **“No resource was found matching this query”** is not necessarily the API result. Use the actual HTTP status and response to determine whether the request succeeded.

## Step 2: Discover SharePoint lists

Run:

```http
GET https://graph.microsoft.com/v1.0/sites/root/lists?$select=id,displayName,name
```

![SharePoint lists returned by Microsoft Graph](../assets/lab-03/03-sharepoint-lists.png)

**Observed:** `200 OK`, with lists including **Eventos** and **Contratos Inválidos** in the test tenant.

| Property | Meaning |
| --- | --- |
| `value` | Array of lists returned by the endpoint. |
| `id` | List identifier to use in later requests. |
| `name` | List name. |
| `displayName` | User-facing list name. |
| `@odata.etag` | Version/concurrency metadata that may appear on resources. |

**Important:** Copy the list ID from *your own response*. The IDs in this tutorial belong to the test tenant and will not work in another environment.

## Step 3: Retrieve items from a list

The general request pattern is:

```http
GET https://graph.microsoft.com/v1.0/sites/root/lists/{list-id}/items?$expand=fields
```

Replace `{list-id}` with an ID obtained in Step 2.

### Example A: An empty list

The **Eventos** list in the test tenant returned:

```json
{
  "value": []
}
```

![Successful request returning an empty list](../assets/lab-03/04-sharepoint-empty-list.png)

**Observed:** `200 OK` with an empty `value` array. This is a successful request with no items, **not** an HTTP error.

### Example B: A list with items

Next, we queried **Contratos Inválidos** using its ID from the list discovery response.

![SharePoint list items and their metadata](../assets/lab-03/05-sharepoint-list-items.png)

**Observed:** `200 OK` and at least one item in `value`.

Common item properties include:

- `id`: identifier of the item within the list.
- `createdDateTime` and `lastModifiedDateTime`: timestamps.
- `webUrl`: link to the item in SharePoint.
- `createdBy`: creator metadata, if returned.
- `eTag`: concurrency/version token.

## Step 4: Explore column values with `$expand=fields`

The `$expand=fields` option requests the list item's **fieldValueSet**, containing SharePoint column values.

![Expanded fields showing SharePoint list column values](../assets/lab-03/06-sharepoint-item-fields.png)

In the test list, the `fields` object contained columns such as:

| Field | What it represents |
| --- | --- |
| `Title` | Item title or file name stored in the list. |
| `Motivo` | A custom text field describing the reason. |
| `DataRevisao` | A custom review date. |
| `CaminhoDocumento` | A custom field containing document link information. |
| `ContentType` | Content type information. |
| `Created` and `Modified` | SharePoint field timestamps. |

The names of custom columns vary between lists. Some fields may have internal names that differ from their display labels.

### Metadata versus column values

- **Item metadata** describes the list item resource: `id`, `webUrl`, `createdBy`, and so on.
- **`fields`** contains values of SharePoint list columns.

For a smaller response, supported endpoints can expand selected fields:

```http
GET https://graph.microsoft.com/v1.0/sites/root/lists/{list-id}/items?$expand=fields($select=Title)
```

> **Optional experiment:** The query above is a documented pattern, but it was not separately validated in this lab. Try it with your list ID and compare the response with the full `$expand=fields` result.

## Hands-on challenges

1. Query your SharePoint root site and identify its `id`, `webUrl`, and `displayName`.
2. Retrieve the lists in the site and choose one list by ID.
3. Query its items. Does `value` contain records or an empty array?
4. Use `$expand=fields` and identify two column values.
5. Explain the difference between item metadata and `fields`.
6. **Bonus:** Try selecting only `Title` in the expanded fields and describe any differences or errors.

<details>
<summary>Show guidance</summary>

1. Use `GET /sites/root`.
2. Use `GET /sites/root/lists?$select=id,displayName,name`.
3. Use `GET /sites/root/lists/{list-id}/items`.
4. Add `?$expand=fields`.
5. Item metadata describes the item resource; `fields` holds SharePoint column values.
6. Try `?$expand=fields($select=Title)` and record what the service returns.

</details>

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `403 Forbidden` | Check `Sites.Read.All`, consent status, and the signed-in user's site access. |
| `404 Not Found` | Verify the site and list IDs and that the resource exists. |
| `200 OK` with `"value": []` | The list may contain no accessible items. Try another list. |
| No custom columns in response | Confirm `$expand=fields` is present. |
| Unexpected column names | Check the list's internal column names in SharePoint. |
| Graph Explorer displays a query hint | Judge success by the HTTP status and response body. |

## Lab complete

You have discovered a SharePoint site, listed its lists, retrieved list items, and inspected column values through Microsoft Graph.

**Next lab:** Authentication and permissions.

[Back to the learning path](../README.md) | [Review Lab 02](02-odata-queries.md)

## References

- [Get site](https://learn.microsoft.com/en-us/graph/api/site-get)
- [List lists](https://learn.microsoft.com/en-us/graph/api/list-list)
- [List items](https://learn.microsoft.com/en-us/graph/api/listitem-list)
- [Microsoft Graph permissions reference](https://learn.microsoft.com/en-us/graph/permissions-reference)
