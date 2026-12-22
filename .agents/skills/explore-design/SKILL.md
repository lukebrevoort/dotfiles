---
name: explore-design
description: Explore and critique competing product UI directions before Luke chooses. Use for alternate flows, visual studies, interaction tradeoffs or reconsidering a screen. Skip prescribed implementation, cosmetic fixes, code review and evidence-only reruns.
---

# Give Luke a decision he can see

## Draw the work twice

For a compact request for alternatives, spend the first sentence on two visibly different compositions of the work. Give a concrete failure and recovery, then pick one provisionally with its reason and cost. State the choice now, even in a short plan. Cut process narration before cutting the sketches. For critique start with the observed friction. Respect a prescribed brief.

1. Name the primary material and what the hand does to it. Keep the same content across sketches. Make one option nearly all one object. In the other, change how much work is visible together and how a person acts across it. If hiding the controls makes the sketches look the same, redraw. Swapping tabs for a rail, colors or metaphors is insufficient.
2. Derive the contrast from the actual job. For Folio keep handwriting on a particular page central in every option. Distinguish writable ink from references. A failed page change must keep the last stroke on its original sheet. For other products find the equivalent thing someone cannot afford to lose. Avoid repeating a stock layout.
3. Stress both with one plausible interruption. Show what stays put and how to recover. When a gesture matters, offer a visible or keyboard path. For another option after praise, actually sketch a new structure. Keep the prior choice open. Use the known task, or label an assumption when context is absent.

For a full study, render the choices. Use a relationship from the work itself to set the rhythm. Challenge the favored option at the point of failure before refining the composition.


For original visual direction, personal taste or generic-looking UI, use the sibling [luke-art-direction](../luke-art-direction/SKILL.md) workflow and return one combined study.

Keep one original thread per deliverable. Check Responsibilities for ownership and Development Workbench for related studies. Use Linear for scope and GitHub for actual behavior. Verify the host and available private workspace, starting with the designated development host. If access fails, name the gap and work from supplied material. Never reopen retired work for an example.

1. Frame one frequent job and one costly mistake. Identify actor, entry, successful exit, device/input, space budget, product rules, data at risk and what Luke has already decided. Mark assumptions. For critique, first point to the specific existing element, observed friction or hypothesis, and consequence.
2. Inspect the current flow and at least one relevant adjacent or analogous product pattern. Link sources where available. State what each solves, what breaks here and one idea to borrow or reject. Distinguish observations from remembered patterns. If references are unavailable, use labeled hypotheses. Avoid inventing user research.
3. Sketch 2–3 **different interaction models** around the same synthetic content, task, viewport and failure. Try changing what users organize around, where they act, or when they commit. Include a low-change option and a surprising but plausible one. Remove color and styling mentally. If the choices reduce to the same sequence with more rows, discard one.
4. Show each option inline or link a private artifact. Use compact wireframes for hierarchy, a state strip for recovery, a clickable local prototype for uncertain gestures or timing. Show the entry, action, result and way back. Specify hierarchy, spacing, type, material and motion only where they support the job. Open and exercise any prototype. Label mocks and untested behavior. On the designated development host prefer a self-contained private HTML comparison when it helps Luke review on iPad. Follow host browser instructions. Keep product code untouched during exploration.
5. Walk the same task through each option. Compare actions, lost space, error cost, discoverability and implementation risk. Test a long label, empty or stale state, interrupted save and recovery when relevant. Check focus order and return, assistive names, large type, target reach, contrast and a non-gesture path. Distinguish inspection from a tested accessibility result.
6. Recommend provisionally against the primary job. Name the strongest objection and what would reverse the choice. Critique the weak point, show a concrete revised detail and retain the original. Ask Luke one decision question before broad implementation. Record his answer, revise and replay the hard case in this thread. Never infer approval from silence or move a board item.

## Copy into the review

> User / task / costly error · constraints and assumptions · current screen and pattern links  
> A and B [sketches] · same scenario · entry → action → result → recovery  
> Even in a short sketch name a keyboard action and show how the label wraps at large type.
> Per option | task cost | space | edge case | accessibility | build risk  
> Proposed direction and why · strongest counterexample · v1 → v2 detail · untested · decision needed

## Folio example, hypothetical

Two “Studio” notebooks on a narrow iPad. A breadcrumb list preserves folder context. A page-first switcher exposes the last sheet immediately but risks opening a namesake. Sketch both with the same page. Borrow the Pages thumbnail's identity cue, reject a hover-only preview. Revise a clipped tile to stack parent folder above title and announce folder, notebook and page. Refusal keeps unsaved ink in place with Retry. Avoid adding a permanent Add Page button to writing controls. A sketch cannot qualify Pencil behavior.

## Make the product recognizable

Before drawing, retrieve the latest approved screen and dated decisions from the original thread or existing product record. Separate Luke's decisions from proposals. If unavailable, state that. Identify the intended first glance, one convention to keep, one to question and a signature detail derived from actual work in this product. Ask what would still identify the product with the logo hidden. Reject generic decoration that competes with the task.

For a visual choice, build a private side-by-side comparison with an A/B switch at narrow widths. [The old standalone example](comparison.html) demonstrates state switching only. Start the visual composition from the product itself and avoid inheriting that example’s layout or styling. Replace its sample content, preserve task state when switching variants and include surrounding navigation at realistic density. Show the hard state without replaying setup. Keep comparison controls outside the simulated product. Never add a product route for a sketch. When execution is unavailable, provide inline sketches and flag uninspected behavior. For motion questions use interaction-polish when available.

Do a separate critique before recommending. Hide the captions, trace the first three things the eye meets and remove one distraction. Challenge the most attractive option with a realistic failure. Show what changed and what was lost. Preserve the earlier view or screenshot. After Luke decides, carry this short note into the original handoff and link the existing record where authorized. Avoid creating a second design history.

> Decision date / source / status (proposed, chosen, superseded) · chosen artifact and version · convention kept · distinctive detail · rejected alternative and cost · condition for reopening · owner

On the next pass, check for superseding decisions and replay the saved counterexample before changing direction.
