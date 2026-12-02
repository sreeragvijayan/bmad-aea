# Refining an existing model

The model already holds work that infrastructure and solution architects, migration planning and the review board rely on, so this run changes it in place and leaves everything it does not touch as it was.

Start from the current state: read every `model/*.yaml` and the Technology Architecture document if one exists, and run the Phase D check as `SKILL.md` gives it. Tell the user what the check found before changing anything, so they can tell what this run fixed from what was already broken.

Change the document first, through `bmad-facilitate` with intent update, then the model to match; a label once used in the document keeps its meaning, so a renamed platform keeps its label and its `id` and gets a new `name`. Other layers' relationships and the review board's records point at ids. Removing an element means removing its relationships in every layer file too; the check's `dangling` errors show any that remain.

Move an open question out of `open_questions` once the user answers it, and model the answer. A new source that contradicts the model is a question for the user, not a silent overwrite.

A request for a gap analysis alone sets or corrects `gap` and `gap_note` on the existing technology services, system software, nodes, devices and networks and changes nothing else in the model; anything else it turns up becomes an open question for a later refinement. It needs no facilitated document: snapshot, set the gaps, and close as `SKILL.md` says, so the gap analysis, export and check report stay current.

Close as `SKILL.md` says, and report what changed this run from the `diff` it runs: elements added, removed, renamed and retyped, relationships added and removed, gap changes, and the open questions resolved and raised.
