Title: 6-8 - Responsive layout
Status: ready-for-dev

Summary:
Ensure the entire frontend application is fully responsive and provides an optimal user experience on desktop, tablet, and mobile devices. This includes layout reflow, touch-friendly interactions, and appropriately sized elements.

Acceptance criteria:
- Desktop (1024px+): sidebar + main content layout, multi-column cards, full tables.
- Tablet (768px-1023px): sidebar collapses to icons or hamburger menu, content area expands.
- Mobile (< 768px): full-width single-column layout, stacked cards, horizontal scroll for tables (or card view), hamburger navigation.
- Touch targets are at least 44x44px (mobile accessibility).
- Text is readable without zooming on all devices (16px+ base font).
- Images and icons scale appropriately (use CSS max-width, object-fit).
- Modals and popovers are full-width on mobile and properly centered on desktop.
- Form inputs are touch-friendly on mobile (large buttons, adequate spacing).
- No horizontal scroll except for intentional elements (e.g., scrollable table).

Implementation tasks:
1. Review and update all components to use responsive Tailwind classes (sm:, md:, lg:, xl:).
2. Update `src/layouts/AppShell.tsx` layout for responsive grid/flex changes.
3. Update ProjectSidebar to use hamburger menu on mobile (use a mobile menu icon/drawer).
4. Update TaskList: on mobile, display as cards instead of table (or make table horizontally scrollable).
5. Update TaskDetail page for single-column layout on mobile.
6. Update Dashboard metrics widget for responsive card layout.
7. Test on real devices or using browser DevTools emulation (Chrome, Firefox).
8. Test touch interactions on mobile (no hover-only controls).
9. Verify performance: lighthouse score >= 90 for performance and accessibility on mobile.
10. Add `viewport` meta tag in `index.html`: `<meta name="viewport" content="width=device-width, initial-scale=1.0">`.

Dev notes:
- Use Tailwind's responsive prefix system: `block md:hidden` hides on mobile, shows on tablet+.
- Flexbox and CSS Grid naturally reflow; use `flex-col` on mobile, `flex-row` on desktop.
- For drawers/modals on mobile, use a dedicated mobile menu component or library (e.g., Headless UI, Radix UI).
- Test keyboard navigation on all screen sizes.
- Use CSS `@media` queries for fine-tuned mobile overrides if needed.

Verification:
- Application looks and functions correctly on desktop, tablet, and mobile screen sizes.
- No horizontal scrolling on mobile (except intentional elements).
- Touch targets are appropriately sized.
- Lighthouse audit score >= 90 on mobile and desktop.
- Text is readable without pinch-zoom on mobile.
- All interactive elements work with touch (no hover-only controls).

