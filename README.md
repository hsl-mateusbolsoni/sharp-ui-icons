# Sharp UI Icons

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="previews/banner-dark.svg">
  <img src="previews/banner.svg" alt="Calendar, chat, folder and credit card icons in outline, filled and duotone, each with sharp, soft and round corners">
</picture>

A free icon set for interfaces: **6,119 icons, each in three styles** (outline, filled and duotone) **and three corners** (sharp, soft and round). It has a core UI set plus thirty-nine industry sets.

Every icon is drawn on a 24 × 24 grid with a 1.5 px stroke and square ends. The geometry is limited to circles and 45° angles, so the whole set reads as one family.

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

### By URL

Every file is also served from GitHub Pages, with nothing to install:

```html
<img src="https://hsl-mateusbolsoni.github.io/sharp-ui-icons/icons/sharp/core/outline/send.svg" width="24" height="24" alt="Send">
```

An `<img>` can't take the text colour. To colour an icon, inline the SVG or use it as a CSS mask:

```css
.icon-send {
  width: 24px; height: 24px; background: currentColor;
  mask: url(https://hsl-mateusbolsoni.github.io/sharp-ui-icons/icons/sharp/core/outline/send.svg) center / contain no-repeat;
}
```

These URLs always serve the latest drawings. Icons are occasionally redrawn; names stay the same. If you need files that never change, copy them into your project.

## Finding icons

**[Search all icons](https://hsl-mateusbolsoni.github.io/sharp-ui-icons/)** by name or by what they're for ("money" finds `wallet`), switch style and corners, then copy the SVG or download it.

On GitHub, press `t` (or open **Go to file**) and type part of a name, such as `shipment`: it lists every style and corner of that icon.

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

## Sets

Each name opens a sheet of the whole set (outline, sharp corners).

| Set | Icons |
|---|---|
| [Core](previews/core.svg) | 1271 |
| [Primitives (arrows, chevrons, check, media controls…)](previews/primitives.svg) | 128 |

<details>
<summary><b>39 industry sets</b> (4,720 icons)</summary>

| Set | Icons |
|---|---|
| [Healthcare](previews/healthcare.svg) | 150 |
| [Logistics](previews/logistics.svg) | 120 |
| [Finance](previews/finance.svg) | 160 |
| [Commerce](previews/commerce.svg) | 163 |
| [Education](previews/education.svg) | 128 |
| [People & HR](previews/people-hr.svg) | 121 |
| [Transportation](previews/transportation.svg) | 128 |
| [Groceries](previews/groceries.svg) | 132 |
| [Tourism](previews/tourism.svg) | 142 |
| [Real Estate](previews/real-estate.svg) | 127 |
| [Energy & Utilities](previews/energy.svg) | 123 |
| [Legal](previews/legal.svg) | 101 |
| [Construction & Trades](previews/construction.svg) | 117 |
| [Cybersecurity & IT](previews/cybersecurity.svg) | 107 |
| [Restaurants](previews/restaurants.svg) | 159 |
| [Automotive & Car Care](previews/automotive.svg) | 116 |
| [Sports & Fitness](previews/sports.svg) | 117 |
| [Smart Home & IoT](previews/smart-home.svg) | 132 |
| [Insurance](previews/insurance.svg) | 96 |
| [Manufacturing & Industry](previews/manufacturing.svg) | 102 |
| [Agriculture & Farming](previews/agriculture.svg) | 117 |
| [Media & Entertainment](previews/media.svg) | 116 |
| [Gaming & Esports](previews/gaming.svg) | 123 |
| [Marketing & Social Media](previews/marketing.svg) | 111 |
| [Cloud & DevOps](previews/cloud.svg) | 96 |
| [AI & Machine Learning](previews/ai.svg) | 113 |
| [Science & Research](previews/science.svg) | 117 |
| [Government & Civic](previews/government.svg) | 118 |
| [Telecom & Connectivity](previews/telecom.svg) | 112 |
| [Aviation & Airports](previews/aviation.svg) | 102 |
| [Maritime & Ports](previews/maritime.svg) | 111 |
| [Beauty & Wellness](previews/beauty.svg) | 118 |
| [Pets & Veterinary](previews/pets.svg) | 108 |
| [Environment & Sustainability](previews/environment.svg) | 113 |
| [Family & Childcare](previews/family.svg) | 122 |
| [Events & Ticketing](previews/events.svg) | 146 |
| [Music & Audio Production](previews/music.svg) | 120 |
| [Photo & Video Production](previews/photo.svg) | 108 |
| [Nonprofit & Charity](previews/nonprofit.svg) | 108 |

</details>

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

## Figma

The same icons are available as a Figma library. Each icon is a component set whose Style property covers every combination: Outline, Filled and Duotone, plus Soft and Round versions of each. The link will be added here once it's published to Figma Community.

## License

[MIT](LICENSE). Free for personal and commercial use, including client work, apps, websites, print and merchandise. You can change the icons however you like.

- **Using the icons in a product or design:** no notice or credit is required.
- **Redistributing the icon files** (in a package, a template, a UI kit or another icon set): include the [LICENSE](LICENSE) file with them.

## Credit

Credit is appreciated, not required. If you'd like to give it:

> Icons by [Sharp UI Icons](https://github.com/hsl-mateusbolsoni/sharp-ui-icons) (MIT)

## Symbols and trademarks

The pack has no company logos. A few icons show symbols that have their own rules:

- **Bluetooth** (`bluetooth`, `bluetooth-*`) and **USB** (`usb`) symbols are trademarks of their owners. Use them to show the feature, not to suggest certification or endorsement.
- **Medical crosses** (in Healthcare and elsewhere): don't show a cross in red on white. That emblem is protected by the Geneva Conventions; any other colour is fine.
- **Hazard and safety signs** (`biohazard`, `radioactive`, `hazmat` and similar) are illustrations, not certified safety signage.

Icons are provided as is, without warranty (see the license).
