Title: 6-7 - Visual status indicators
Status: ready-for-dev

Summary:
Create a cohesive visual design system for task status and priority indicators, including color palettes, icons, and animations that provide intuitive feedback to the user.

Acceptance criteria:
- Status colors: "Not Started" -> gray, "In Progress" -> blue, "Done" -> green, "On Hold" -> orange, "Cancelled" -> red.
- Priority levels have distinct visual representations (icons and colors): "High" (red up-arrow), "Medium" (yellow dash), "Low" (green down-arrow).
- Status badges are displayed as rounded pills with icon + text.
- Priority icons are small and easily recognizable.
- Color palette is accessible (WCAG AA contrast ratios).
- Hover states on badges provide tooltips or subtle animations.
- Animations for status changes (fade, slide, or pulse effect).
- Consistent styling across all components (dashboard, task list, task detail, project sidebar).

Implementation tasks:
1. Create `src/constants/colors.ts` with color palette (status, priority, semantic colors).
2. Create `src/constants/icons.ts` mapping status/priority to icon components (using a library like react-icons or heroicons).
3. Create `src/components/StatusBadge.tsx` with color mapping and animations.
4. Create `src/components/PriorityBadge.tsx` similar to StatusBadge.
5. Create `src/styles/animations.css` or Tailwind animations for status transitions.
6. Create `src/utils/statusUtils.ts` with helper functions (getStatusColor, getPriorityIcon, etc.).
7. Update all existing components (StatusBadge, PriorityIcon in TaskRow, etc.) to use the design system.
8. Verify color contrast ratios using a tool (axe, or manual check).
9. Test animations in browser; ensure no performance issues.
10. Create a visual design guide document (or Storybook story for future).

Dev notes:
- Use Tailwind classes for colors (e.g., `bg-green-500`, `text-red-600`) or CSS variables for flexibility.
- Icons: consider react-icons (Heroicons, Feather) for lightweight option, or Radix UI for accessible components.
- Animations: use Tailwind's animation utilities or CSS keyframes for performance.
- Ensure semantic color usage: don't rely on color alone for meaning (e.g., also use text or icons).

Verification:
- All status and priority badges display correct colors and icons.
- Color contrast meets WCAG AA standards (check with accessibility tool).
- Animations play smoothly without jank (60 fps).
- Visual design is consistent across all pages (dashboard, task list, detail, sidebar).
- Hover/interaction states are intuitive and provide feedback.

