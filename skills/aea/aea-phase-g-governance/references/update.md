# Updating Phase G Governance Records

When refining an existing Phase G governance run:
1. Read the existing governance notes and `{architecture_repository}/model/implementation.yaml` (and `motivation.yaml` if requirements/constraints were appended).
2. Preserve prior contracts, compliance assessments, dispensations, and open questions unless explicitly superseded or resolved by the user.
3. Re-run `aea_model.py check --phase g`, `render`, and `diff` after applying updates.