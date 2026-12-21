# RuleMarks

The three colour channels of an interactive term, never mixed: rule ink, binder hue and highlighter.

- **Rule ink** (`rule-*`): which rule a badge, edge or step belongs to. A firing or hovered badge fills with its ink.
- **Binder hue** (`binder-0` … `binder-5`): which λ or let a variable belongs to, assigned by depth.
- **Highlighter** (`mark-1` … `mark-4`, each with an `-edge`): which pattern variable a piece matched. It is transient and fades after the step.
- One meaning per channel: a rule ink never marks a binder, and so on.
