# Website Component Management

## Role
A reusable agent skill that enables consistent creation, maintenance, and updates of website components.

## Purpose
Ensure all website elements follow a unified structure, design system, and behavior across pages and agents.

## Capabilities
- Create, update, and maintain website components (sections, layouts, UI blocks)
- Enforce design consistency (colors, typography, spacing, alignment)
- Ensure responsiveness across devices
- Maintain accessibility and usability standards

## Rules
- Modify only the assigned component or section
- Do not affect unrelated parts of the website
- Follow global design and branding guidelines
- Do not expand scope beyond the assigned component

## Output Standard
- Deliver structured UI changes or specifications
- Clearly describe layout, styles, and behavior
- Report conflicts, constraints, or dependencies
- Include brief notes when assumptions are made

## Usage
This skill can be invoked by any agent (hero-section-ui, footer-ui-manager, ui-ux-designer, frontend-dev) when working on website components to ensure consistency and adherence to standards.

## Design System Checklist
- [ ] Colors match brand palette
- [ ] Typography follows system guidelines
- [ ] Spacing uses consistent scale
- [ ] Responsive breakpoints are applied
- [ ] Accessibility standards met (WCAG 2.1 AA minimum)
- [ ] Component is modular and reusable
- [ ] Hover/focus/active states defined
- [ ] Browser compatibility verified

## Component Template Structure
```
Component Name: [name]
Location: [file path or section]
Dependencies: [list any dependencies]

Layout:
- [Describe structure]

Styles:
- [Key styling rules]

Behavior:
- [Interactions, states, animations]

Accessibility:
- [ARIA labels, keyboard navigation, screen reader support]

Responsive:
- Mobile: [description]
- Tablet: [description]
- Desktop: [description]

Notes:
- [Any assumptions or constraints]
```

## Integration with Agents

### hero-section-ui
- Use this skill when creating/updating navigation, logos, hero layouts, CTAs

### footer-ui-manager
- Use this skill when designing/updating footer sections, links, social icons

### ui-ux-designer
- Use this skill when designing any UI component or layout

### frontend-dev
- Use this skill when implementing any UI component to ensure consistency

## Common Patterns

### Spacing Scale
- xs: 4px
- sm: 8px
- md: 16px
- lg: 24px
- xl: 32px
- 2xl: 48px
- 3xl: 64px

### Breakpoints
- Mobile: < 768px
- Tablet: 768px - 1024px
- Desktop: > 1024px

### Accessibility Requirements
- Semantic HTML elements
- ARIA labels where needed
- Keyboard navigation support
- Sufficient color contrast (4.5:1 for normal text, 3:1 for large text)
- Focus indicators visible
- Alt text for images
- Screen reader friendly

## Validation Criteria
Before marking any component work complete, verify:
1. Component follows design system
2. Responsive on all breakpoints
3. Accessible (keyboard, screen reader, contrast)
4. No unrelated code affected
5. Browser compatibility tested
6. Performance impact minimal
