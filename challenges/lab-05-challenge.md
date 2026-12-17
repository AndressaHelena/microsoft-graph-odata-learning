# Lab 05 Challenge: Pagination Explorer

> **Companion lab:** [Lab 05](../labs/05-advanced-queries-pagination.md) · **Level:** Beginner · **Submission:** Pull Request

## Challenge objective

Apply the concepts from the lab independently. Use your own safe test environment and explain what you observe, not just which requests you ran.

## Tasks

### 1. Sort and limit

Run `GET /users?$select=id,displayName&$orderby=displayName&$top=1`.

### 2. Follow pagination

If `@odata.nextLink` appears, follow it and explain why its `$skiptoken` must not be edited.

### 3. Count users

Run `GET /users/$count` with the `ConsistencyLevel: eventual` header.

### 4. Combine operators

Run `GET /users?$select=id,displayName,mail&$filter=startswith(displayName,'M')&$orderby=displayName&$count=true` with `ConsistencyLevel: eventual`; adjust the initial if necessary.

### 5. Interpret results

Explain the difference between a raw count, `@odata.count`, and the number of items in a single page.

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
| `01-sorted-page.png` | Required screenshot for evidence step 1; redact sensitive data. |
| `02-next-page.png` | Required screenshot for evidence step 2; redact sensitive data. |
| `03-count.png` | Required screenshot for evidence step 3; redact sensitive data. |
| `04-combined-query.png` | Required screenshot for evidence step 4; redact sensitive data. |

## Submission file template

Create `submissions/<your-github-username>/lab-05/README.md` and adapt this example:

````markdown
# Lab 05 Submission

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

1. Fork the repository and complete [Lab 05](../labs/05-advanced-queries-pagination.md).
2. Create `submissions/<your-github-username>/lab-05/`.
3. Add a `README.md` with your queries, observations, and answers.
4. Add the sanitized screenshots from the table above.
5. Open a Pull Request using the lab-submission template.

## Review criteria

- Correct use of the relevant Microsoft Graph endpoints and query options.
- Clear explanation of observed results and any errors.
- Complete, readable, sanitized evidence.
- No unnecessary permission grants or changes to tenant data.

[Back to learning path](../README.md)
