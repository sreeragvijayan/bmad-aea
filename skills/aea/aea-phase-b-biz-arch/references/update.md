# Refining an existing model

The model already holds work that other phases and the review board rely on, so this run changes it in place and leaves everything it does not touch as it was.

Start from the current state: read every `model/*.yaml`, including the Application and Technology layers that Phases C and D may have added, and run the check as `SKILL.md` gives it. Tell the user what the check found before changing anything, so they can tell what this run fixed from what was already broken.

Keep every element's `id`. Other layers' relationships and the review board's records point at ids, so a renamed capability keeps its id and gets a new `name`. Removing an element means removing its relationships in every layer file too; the check's `dangling` errors show any that remain.

Move an open question out of `open_questions` once the user answers it, and model the answer. A new source that contradicts the model is a question for the user, not a silent overwrite.

A request for a gap analysis alone sets or corrects `gap` and `gap_note` on the existing elements and changes nothing else in the model; anything else it turns up becomes an open question for a later refinement. Its close is the same, so the gap analysis, export and check report stay current.

Close as `SKILL.md` says, and report what changed this run from the `diff` it runs: elements added, removed, renamed and retyped, gap changes, and the open questions resolved and raised.
