---
name: interaction-polish
description: Critique or refine a specific interaction, transition, gesture, feedback delay or repeated action. Use for motion feel, interruption and accessible alternatives. Skip broad concept selection, static styling and general performance benchmarks.
---

# Make the next input predictable

Use the existing deliverable thread, approved interaction and platform conventions. Inspect the real component and capture current behavior if authorized. Otherwise label a proposed state sketch. Preserve ownership, data and approval boundaries. Do not change product code during a critique.

1. Name the user's intent, input device, frequency and action that must remain possible. Compare a first use with a burst of ten. Ask what motion conveys (continuity, direction, confirmation). Remove decorative delay from frequent actions. Keep the static alternative legible.
2. Draw the state sequence below. Separate immediate acknowledgment, tentative visual state and durable commit. Define which event owns identity, which callbacks can arrive late, and what cancels or reverses. Never let animation completion silently commit data. Preserve focus, selection and scroll anchor. Keep unsaved work on refusal. Make Retry safe to repeat.
3. Specify origin, direction, easing and duration as proposals tied to platform conventions. Match direct manipulation to the finger. On interruption start from the current presentation, never jump back to an obsolete target. Give an equivalent keyboard or button action, an assistive announcement on meaningful change and reduced motion without loss of status. Respect a preference change during playback.
4. Exercise a single action, burst, reversal mid-transition, cancellation, background/resume and delayed or refused response. Check loading, optimistic feedback and rollback, large text, focus, hit targets and competing gestures. Compare current and revised states under the same inputs. For real timing report input-to-visible-feedback and input-to-commit separately, with instruments, sample counts and spread. Use verify-evidence for claims. A sketch or simulator cannot establish device feel.

> Event | visible state | committed identity | pending work | interruption / recovery | accessible cue  
> Keep / change / remove · tradeoff · observed versus proposed · replay link and limits

**Example** — A notebook shows page 8. Two settled advances commit 9 and 10. A third drag previews 11. A reversal before the threshold cancels to 10, while a reversal after commit goes from 11 to 10. Ignore obsolete completion callbacks. With Reduce Motion use immediate page replacement and an announced page number. A button must reach the same destination.
