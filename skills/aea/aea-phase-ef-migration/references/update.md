# Refining an existing migration plan

The model already holds a roadmap that the review board, the programme and solution design rely on, so this run changes it in place and leaves everything it does not touch as it was.

Start from the current state: read every `model/*.yaml`, `views/roadmap.md` and the Migration Plan document if one exists, and run the Phase E/F check as `SKILL.md` gives it. Tell the user what the check found before changing anything, so they can tell what this run fixed from what was already broken.

An earlier phase refined since the plan was written is the usual reason for this run: the roadmap's "Not on the roadmap yet" list and `change-delivered` findings show new or enhanced elements no work package delivers yet, and `dangling` errors show deliverables or plateaus pointing at elements that phase removed. Bring each to the user rather than fixing it silently.

Change the document first, through `bmad-facilitate` with intent update, then the model to match; a label once used in the document keeps its meaning, so a renamed work package keeps its label and its `id` and gets a new `name`. A work package already handed to Winston may have a design built on it: put any change to its scope, deliverables or order to the user as a change to that design, not only to the plan. Removing an element means removing its relationships in every layer file too, the work-package assignments in `business.yaml` included.

Move an open question out of `open_questions` once the user answers it, and model the answer. A new source that contradicts the model is a question for the user, not a silent overwrite.

A request to resequence alone changes `order` on plateaus and the `triggering` relationships among plateaus, work packages and implementation events, and nothing else; anything else it turns up becomes an open question for a later refinement. It needs no facilitated document: snapshot, resequence, and close as `SKILL.md` says, so the roadmap, export and check report stay current.

Close as `SKILL.md` says, and report what changed this run from the `diff` it runs: elements added, removed, renamed and retyped, relationships added and removed, and the open questions resolved and raised.
