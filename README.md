# Sharp UI Icons

![Sharp UI Icons in outline, filled and duotone](previews/banner.svg)

A free icon set for interfaces: **1,563 icons, each in three styles** (outline, filled and duotone). It has a core UI set plus nine industry sets.

Every icon is drawn on a 24 × 24 grid with a 1.5 px stroke, square ends and sharp corners. The geometry is limited to circles and 45° angles, so the whole set reads as one family.

## Sets

| Set | Icons | Preview |
|---|---|---|
| Core | 774 | [core](previews/core.svg) |
| Healthcare | 75 | [healthcare](previews/healthcare.svg) |
| Logistics | 75 | [logistics](previews/logistics.svg) |
| Finance | 75 | [finance](previews/finance.svg) |
| Commerce | 75 | [commerce](previews/commerce.svg) |
| Education | 75 | [education](previews/education.svg) |
| People & HR | 75 | [people-hr](previews/people-hr.svg) |
| Transportation | 75 | [transportation](previews/transportation.svg) |
| Groceries | 75 | [groceries](previews/groceries.svg) |
| Tourism | 75 | [tourism](previews/tourism.svg) |
| Primitives (arrows, chevrons, check, media controls…) | 114 | [primitives](previews/primitives.svg) |

The industry sets cover the actions and states products in each field actually show (`prescription-refill`, `shipment-delayed`, `card-freeze`), as well as the classic objects.

## Styles

- **Outline:** the default, a 1.5 px line.
- **Filled:** a solid silhouette, with interior detail cut out.
- **Duotone:** the outline, plus the main shape tinted at 20% opacity.

## Usage

Files are at `icons/<set>/<style>/<name>.svg`:

```
icons/healthcare/outline/stethoscope.svg
icons/finance/filled/wallet.svg
icons/core/duotone/calendar.svg
```

Every SVG uses `fill="currentColor"`, so the icons take the surrounding text colour:

```html
<span style="color: #0a66c2"><!-- paste the SVG here --></span>
```

```css
.icon { width: 24px; height: 24px; color: inherit; }
```

They are drawn for 24 px and stay crisp at 16, 20, 32 and 48 px. Strokes are already converted to shapes, so scaling never changes the line weight ratio.

## Finding icons

`metadata.json` lists every icon with its set, a title, what it depicts, its typical UI use and search tags:

```json
"card-freeze": {
  "set": "finance",
  "title": "Card freeze",
  "depicts": "Card with a snowflake",
  "use": "Freeze card",
  "tags": ["card freeze", "lock card", "snowflake", "credit card", "security"]
}
```

## Figma

The same icons are available as a Figma library, with each icon a component set (Style = Outline / Filled / Duotone). The link will be added here once it's published to Figma Community.

## License

[MIT](LICENSE). Free for personal and commercial use. Keep the license notice when you redistribute the files.
