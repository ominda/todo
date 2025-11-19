Title: 6-9 - Keyboard navigation support
Status: ready-for-dev

Summary:
Implement full keyboard navigation support to ensure the application is accessible to keyboard-only users and power users who prefer keyboard shortcuts. This includes tab navigation, focus management, and global keyboard shortcuts.

Acceptance criteria:
- Tab navigation cycles through all interactive elements (links, buttons, inputs, dropdowns) in logical order.
- Focus state is always visible (outline, highlight, or custom indicator).
- Modals trap focus (tab doesn't leave the modal until closed).
- Escape key closes modals, popovers, and dropdowns.
- Enter key submits forms and activates buttons (when focused).
- Arrow keys navigate within dropdowns, menus, and tables (if implemented as `role="grid"` or `role="listbox"`).
- Global shortcuts: `Ctrl+K` opens a command palette or search (optional but nice to have).
- Skip links allow jumping to main content (optional; helpful for screen reader users).
- Form validation errors are announced via ARIA `role="alert"`.

Implementation tasks:
1. Audit all interactive components for focusability: ensure buttons, links, inputs have `tabIndex` when needed.
2. Use semantic HTML: `<button>`, `<a>`, `<input>`, `<select>` are naturally keyboard-accessible.
3. Add `onKeyDown` handlers for Escape (close modals), Enter (submit), Arrow keys (navigate in lists).
4. Create a `useFocusTrap.ts` hook for focus management in modals.
5. Create a keyboard shortcuts system: `src/hooks/useKeyboardShortcuts.ts`.
6. Add focus-visible CSS: `:focus-visible { outline: 2px solid blue; }` for clear focus indicators.
7. Test with keyboard only (no mouse) on all pages and components.
8. Use ARIA attributes for semantic meaning: `aria-label`, `aria-describedby`, `role`, `aria-hidden`.
9. Test with a screen reader (NVDA, JAWS, or VoiceOver on Mac).
10. Document keyboard shortcuts in a help page or modal.

Dev notes:
- React components should use semantic HTML where possible; avoid `<div>` for buttons/links.
- Focus management: use `useRef()` and `.focus()` for programmatic focus (e.g., after modal opens or item deleted).
- Keyboard event handlers: use `onKeyDown` for immediate response (e.g., Escape), `onKeyPress` for text input.
- ARIA: use `aria-label` on icon buttons, `aria-describedby` to link error messages to inputs, `role="alert"` for live regions.

Verification:
- Entire application is navigable using only Tab and Arrow keys.
- Focus state is visible at all times.
- Modals trap focus and Escape closes them.
- Form submission works with keyboard.
- Keyboard shortcuts (if implemented) are documented and work consistently.
- Screen reader testing: all interactive elements and form labels are announced correctly.

