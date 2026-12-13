# Contributing to CivicConnect

## Branches

| Branch | Purpose |
|---|---|
| `main` | Stable, demo-ready versions only. Never commit directly. |
| `develop` | Integration branch. All feature branches merge here via pull request. |
| `feature/<name>` | New work, branched from `develop` |
| `fix/<name>` | Bug fixes, branched from `develop` |
| `docs/<name>` | Documentation-only changes |

Planned feature branches: `feature/authentication`, `feature/report-management`, `feature/moderation`, `feature/institutions`, `feature/notifications`, `feature/admin-dashboard`.

Use lowercase and hyphens. Include the Trello card ID where helpful, e.g. `feature/dev-03-authentication`.

## Commit messages

Format: `type(scope): short summary`, in English, imperative mood.

Types: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, `ci`.

Examples:
- `feat(auth): add refresh token rotation`
- `fix(reports): reject RESOLVED without evidence`
- `docs(readme): add database setup steps`

Reference the card or issue in the body: `Refs DEV-03` or `Closes #12`.

## Pull request workflow

1. Create an issue (or use an existing one) linked to a Trello card.
2. Branch from `develop`.
3. Commit small, meaningful changes.
4. Open a pull request into `develop` and fill in the template.
5. At least one teammate reviews. The author does not merge their own PR without review.
6. CI (lint and tests) must pass.
7. Squash or merge, then delete the branch.
8. Move the Trello card to the next list.

`develop` is merged into `main` only for milestones and the final submission.

## Definition of done

- Code reviewed through a pull request
- Tests written and passing
- Business rules enforced on the backend
- Related documentation updated
- Linked to a requirement ID where applicable
- No secrets in the repository

## Issues and task tracking

Trello is the planning board; GitHub issues track implementation work. Put the Trello card ID (e.g. `DEV-04`) in the issue and PR.

## Team rules

- Each developer works on assigned branches.
- Ask for review early; respond to review comments within a day where possible.
- Never upload secrets or real credentials.
