# Lab 03 Challenge: SharePoint Data Explorer

> **Companion lab:** [Lab 03](../labs/03-sharepoint-data.md) · **Level:** Beginner · **Submission:** Pull Request

## Challenge objective

Apply the concepts from the lab independently. Use your own safe test environment and explain what you observe, not just which requests you ran.

## Tasks

### 1. Find a site

Use `GET /sites/root` or a SharePoint site you can access; identify `id`, `webUrl`, and `displayName`.

### 2. Discover lists

Run `GET /sites/root/lists?$select=id,name,displayName` (adjust site ID if needed).

### 3. Read list items

Choose a non-sensitive list with items and run `GET /sites/root/lists/{list-id}/items?$expand=fields`.

### 4. Explain the data

Compare item metadata (`id`, `webUrl`) with SharePoint column values inside `fields`.

## Submission checklist

- [ ] I included the **required `README.md`** with queries, observed HTTP statuses, results, and explanations.
- [ ] I included **all required PNG screenshots** listed below.

- [ ] I completed the tasks and explained the results in my own words.
- [ ] I included only sanitized screenshots.
- [ ] I did not include tokens, credentials, real user identifiers, email addresses, or sensitive organizational data.
- [ ] I checked that all screenshots correspond to the requests described.

## Required evidence

**Both the Markdown report and every screenshot listed below are mandatory.** The PR validator checks the files, while the maintainer reviews their content and privacy.

- **Markdown:** `README.md` with your queries, observed HTTP statuses, and short explanations of the results.
- **Screenshots:** Each PNG in the table, showing the request and response (or permissions view) with sensitive values redacted.

| File | Evidence |
|---|---|
| `01-site.png` | Required screenshot for evidence step 1; redact sensitive data. |
| `02-lists.png` | Required screenshot for evidence step 2; redact sensitive data. |
| `03-items-fields.png` | Required screenshot for evidence step 3; redact sensitive data. |

## Submission file template

Create `submissions/<your-github-username>/lab-03/README.md` and adapt this example:

````markdown
# Lab 03 Submission

**GitHub username:** @your-github-username

## Queries and results

### Task 1

```http
GET https://graph.microsoft.com/v1.0/...
```

- **HTTP status:** 200 OK (replace with your actual status)
- **What I observed:** Explain the response without sharing sensitive values.
- **Evidence:** Reference the corresponding PNG filename.

### Remaining tasks

Repeat the request, status, observation, and evidence for each task.

## What I learned

Write 2–4 sentences explaining the main concepts and any errors you resolved.
````

> Replace the placeholder request and sample HTTP status with your real observations. Never include access tokens, personal data, or unredacted continuation URLs.

## How to submit

1. Fork the repository and complete [Lab 03](../labs/03-sharepoint-data.md).
2. Create `submissions/<your-github-username>/lab-03/`.
3. Add a `README.md` with your queries, observations, and answers.
4. Add the sanitized screenshots from the table above.
5. Open a Pull Request using the lab-submission template.

## Review criteria

- Correct use of the relevant Microsoft Graph endpoints and query options.
- Clear explanation of observed results and any errors.
- Complete, readable, sanitized evidence.
- No unnecessary permission grants or changes to tenant data.

[Back to learning path](../README.md)
