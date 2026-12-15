# Lab 01 Challenge: Your First Microsoft Graph Query

**Difficulty:** Beginner | **Estimated time:** 10–15 minutes

Complete [Lab 01](../labs/01-first-graph-query.md) before attempting this challenge.

## Tasks

1. Sign in to Microsoft Graph Explorer.
2. Run `GET https://graph.microsoft.com/v1.0/me`.
3. Run `GET https://graph.microsoft.com/v1.0/me?$select=id,displayName,mail`.
4. Modify `$select` to request `displayName,userPrincipalName`.
5. Compare the responses and explain how `$select` changes the returned properties.

## Required evidence

- **Screenshot A:** `GET /me` with request and HTTP status visible.
- **Screenshot B:** A `$select` request with HTTP status and response property names visible.
- **Markdown:** Your queries, observed HTTP statuses, and a 2–4 sentence explanation of the differences.

Do not include actual access tokens or personal values in the screenshots. It is enough to show property names and the shape of the response.

## Submission file template

Create `submissions/<your-github-username>/lab-01/README.md` in your fork:

```markdown
# Lab 01 Submission

**GitHub username:** @yourusername

## Queries executed

1. `GET https://graph.microsoft.com/v1.0/me` — Status: ...
2. `GET https://graph.microsoft.com/v1.0/me?$select=id,displayName,mail` — Status: ...
3. `GET https://graph.microsoft.com/v1.0/me?$select=displayName,userPrincipalName` — Status: ...

## Evidence

![First request](01-first-query.png)
![Select properties](02-select.png)

## What I learned

Write 2–4 sentences in your own words.

## Privacy checklist

- [ ] No tokens, secrets, or credentials
- [ ] Personal and tenant-specific values are redacted
- [ ] Screenshots show the relevant request and HTTP status
```

## How to submit

1. Commit your submission and screenshots to your fork.
2. Open a Pull Request to the upstream repository's default branch.
3. Use the provided PR template and link to your submission folder.

**Success criteria:** Correct GET requests, meaningful evidence, and an accurate explanation of `$select`.
