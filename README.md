# Sharp UI Icons

![Sharp UI Icons in outline, filled and duotone](previews/banner.svg)

A free icon set for interfaces: **3,904 icons, each in three styles** (outline, filled and duotone) **and three corners** (sharp, soft and round). It has a core UI set plus thirty-nine industry sets.

Every icon is drawn on a 24 × 24 grid with a 1.5 px stroke and square ends. The geometry is limited to circles and 45° angles, so the whole set reads as one family.

## Sets

| Set | Icons | Preview |
|---|---|---|
| Core | 813 | [core](previews/core.svg) |
| Healthcare | 82 | [healthcare](previews/healthcare.svg) |
| Logistics | 81 | [logistics](previews/logistics.svg) |
| Finance | 82 | [finance](previews/finance.svg) |
| Commerce | 81 | [commerce](previews/commerce.svg) |
| Education | 81 | [education](previews/education.svg) |
| People & HR | 80 | [people-hr](previews/people-hr.svg) |
| Transportation | 80 | [transportation](previews/transportation.svg) |
| Groceries | 80 | [groceries](previews/groceries.svg) |
| Tourism | 80 | [tourism](previews/tourism.svg) |
| Real Estate | 75 | [real-estate](previews/real-estate.svg) |
| Energy & Utilities | 75 | [energy](previews/energy.svg) |
| Legal | 75 | [legal](previews/legal.svg) |
| Construction & Trades | 75 | [construction](previews/construction.svg) |
| Cybersecurity & IT | 75 | [cybersecurity](previews/cybersecurity.svg) |
| Restaurants | 75 | [restaurants](previews/restaurants.svg) |
| Automotive & Car Care | 75 | [automotive](previews/automotive.svg) |
| Sports & Fitness | 75 | [sports](previews/sports.svg) |
| Smart Home & IoT | 75 | [smart-home](previews/smart-home.svg) |
| Insurance | 75 | [insurance](previews/insurance.svg) |
| Manufacturing & Industry | 75 | [manufacturing](previews/manufacturing.svg) |
| Agriculture & Farming | 75 | [agriculture](previews/agriculture.svg) |
| Media & Entertainment | 75 | [media](previews/media.svg) |
| Gaming & Esports | 75 | [gaming](previews/gaming.svg) |
| Marketing & Social Media | 75 | [marketing](previews/marketing.svg) |
| Cloud & DevOps | 75 | [cloud](previews/cloud.svg) |
| AI & Machine Learning | 75 | [ai](previews/ai.svg) |
| Science & Research | 75 | [science](previews/science.svg) |
| Government & Civic | 75 | [government](previews/government.svg) |
| Telecom & Connectivity | 75 | [telecom](previews/telecom.svg) |
| Aviation & Airports | 75 | [aviation](previews/aviation.svg) |
| Maritime & Ports | 75 | [maritime](previews/maritime.svg) |
| Beauty & Wellness | 75 | [beauty](previews/beauty.svg) |
| Pets & Veterinary | 75 | [pets](previews/pets.svg) |
| Environment & Sustainability | 75 | [environment](previews/environment.svg) |
| Family & Childcare | 75 | [family](previews/family.svg) |
| Events & Ticketing | 75 | [events](previews/events.svg) |
| Music & Audio Production | 75 | [music](previews/music.svg) |
| Photo & Video Production | 75 | [photo](previews/photo.svg) |
| Nonprofit & Charity | 75 | [nonprofit](previews/nonprofit.svg) |
| Primitives (arrows, chevrons, check, media controls…) | 114 | [primitives](previews/primitives.svg) |

The industry sets cover the actions and states products in each field actually show (`prescription-refill`, `shipment-delayed`, `card-freeze`), as well as the classic objects.

## Styles

- **Outline:** the default, a 1.5 px line.
- **Filled:** a solid silhouette, with interior detail cut out.
- **Duotone:** the outline, plus the main shape tinted at 20% opacity.

## Corners

Every icon comes in three corner variants, each in all three styles:

- **Sharp:** the default. Corners are crisp, and line ends are square.
- **Soft:** corners and line ends rounded with a radius of 2.
- **Round:** corners and line ends rounded with a radius of 4, for a friendlier look.

Only the corners change. The drawing, the stroke weight and the 45° geometry stay the same, so the three variants can be swapped without moving anything.

## Usage

Files are at `icons/<corner>/<set>/<style>/<name>.svg`:

```
icons/sharp/healthcare/outline/stethoscope.svg
icons/soft/finance/filled/wallet.svg
icons/round/core/duotone/calendar.svg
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

The same icons are available as a Figma library. Each icon is a component set whose Style property covers every combination: Outline, Filled and Duotone, plus Soft and Round versions of each. The link will be added here once it's published to Figma Community.

## License

[MIT](LICENSE). Free for personal and commercial use. Keep the license notice when you redistribute the files.
