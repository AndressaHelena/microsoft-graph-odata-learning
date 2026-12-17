# Lab 03 Challenge: SharePoint Data Explorer

> **Companion lab:** [Lab 03](../labs/03-sharepoint-data.md) · **Level:** Beginner · **Submission:** Pull Request

## Mission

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

- [ ] I completed the tasks and explained the results in my own words.
- [ ] I included only sanitized screenshots.
- [ ] I did not include tokens, credentials, real user identifiers, email addresses, or sensitive organizational data.
- [ ] I checked that all screenshots correspond to the requests described.

## Suggested evidence

| File | Evidence |
|---|---|
| `01-site.png` | Screenshot for evidence step 1; redact sensitive data. |
| `02-lists.png` | Screenshot for evidence step 2; redact sensitive data. |
| `03-items-fields.png` | Screenshot for evidence step 3; redact sensitive data. |

## How to submit

1. Fork the repository and complete [Lab 03](../labs/03-sharepoint-data.md).
2. Create `submissions/<your-github-username>/lab-03/`.
3. Add a `README.md` with your queries, observations, and answers.
4. Add the sanitized screenshots from the table above.
5. Open a Pull Request using the lab-submission template.

> **Repository maintainer note:** The existing automated PR validator was initially configured for Lab 01. Extend its rules before requiring automatic checks for this challenge; otherwise new submissions may not be validated as intended.

## Review criteria

- Correct use of the relevant Microsoft Graph endpoints and query options.
- Clear explanation of observed results and any errors.
- Complete, readable, sanitized evidence.
- No unnecessary permission grants or changes to tenant data.

[Back to learning path](../README.md)
