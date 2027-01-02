# Design: lessons and techniques

> Entries come from the public web and creator content. **verified** = checked against the project's own page or repo; **creator's claim** = repeated from the creator or vendor, not checked; finance, law, tax, crypto and health items are claims only and not advice. Not affiliated with any listed project.


## Image, graphic & brand design

- **Canva Blend Image text-through-photo technique**: Technique for a text-through-photo effect in Canva. Make white text, download it as an image, upload it with a photo, open Apps then Blend Image, pick text first and photo second, then tune scale, offset and rotation.
- **Font pairings for video and design**: Font pairing advice: pair a strong heavy title font with a calm soft body font. Examples include SF Pro Black with SF Pro, DM Sans Black with SF Pro, and a Bebas-style display with a regular body.

## Web & app design

- **20 principles of UX and animation**: Reference list of 12 Disney animation principles plus UX laws (Hick, Miller, Doherty, Postel, Jakob, Pareto), with UI uses such as springy button presses, ease-in-out, 100-300 ms feedback timing and 44-48 px tap targets. ([link](https://lawsofux.com))
- **App UX teardown: loading screen, round cards, light background, hidden game**: Teardown of a coffee chain's app: eye-catching loading screen, clean UI, round-edged cards for a premium feel, light background so drinks stand out, and a hidden Snake game to build habit.
- **Contact forms: require only name and email**: Long contact forms lose leads (claimed 38% finish). Keep only name and email required and make other fields optional.
- **CSS gradients in oklch avoid the grey midpoint**: A blue-to-orange gradient shows a grey middle band because browsers blend in sRGB. Writing linear-gradient(in oklch, ...) interpolates by lightness, chroma and hue and keeps it bright. ([link](https://developer.mozilla.org/en-US/docs/Web/CSS/gradient/linear-gradient))
- **CSS text-wrap: balance for short headings**: Avoid a lone word on a headline's last line: text-wrap: balance equalises lines for short slogans but squeezes real sentences, so fix the wording first. ([link](https://developer.mozilla.org/en-US/docs/Web/CSS/text-wrap))
- **CSS text-wrap: pretty for body text**: Text-wrap: pretty favours fewer orphans for body copy and long headings, at some speed cost. the creator says only "Text Wrap", so this is inferred. ([link](https://developer.mozilla.org/en-US/docs/Web/CSS/text-wrap))
- **Do not use emojis as UI icons**: Web design rule: emojis render differently on iPhone, Android and Windows and cannot match a brand, so use one icon library everywhere instead. Emojis are fine in chat and user content. Audit with rg to find leftover emojis.
- **Dropdown menu: nested hover radius (outer minus gap)**: For menu hover states, set the inner radius to the outer radius minus the gap.
- **Dropdown menu: safe-triangle hover for submenus**: Use a safe-triangle area so a submenu does not snap shut when the pointer moves diagonally toward it.
- **Five fixes for premium-feeling dropdown menus**: Uniform tall rows; one icon family with quieter right-aligned shortcuts and delete separated at the bottom; matched hover radius; animation that grows from the trigger button; safe-triangle submenu hover.
- **Fix the website before buying more ads**: Claim that if visits rise but enquiries stay at zero, fix the site first with three checks: clarity within 5 seconds, an obvious next action and visible trust signals.
- **Grayscale-screenshot check for AI-generated pages**: AI defaults to the average look (purple gradient, gradient headline, neon glow, glass cards). Screenshot the page in grayscale: if hierarchy survives, colour was not faking it. Pick one deliberate accent colour.
- **Icon-only row actions with overflow menu and tooltips (Claude Code prompt technique)**: Tell Claude Code to replace labelled buttons with familiar icons, keep three primary actions visible, move the rest into a three-dot menu, add tooltips, then verify by hovering each icon.
- **Mobile web: input font 16px, svh units, 44pt targets, keep zoom**: Mobile-web checklist from a skit: iOS Safari zooms inputs under 16px; h-screen (100vh) hides content under the address bar, so use min-h-[100svh]; touch targets should be at least 44pt; do not fix zoom with maximum-scale=1 or user-scalable=no.
- **Name a UI design style in AI coding prompts**: Technique: name a UI style explicitly in prompts to Cursor, Claude, Lovable or Bolt to steer the look. Ten styles listed including Glassmorphism, Brutalism, Liquid Glass and Bento Grid.
- **Nested border-radius rule**: A UI rule for rounded corners: inner radius equals outer radius minus padding, also minus border width. Once padding passes about 24px, give the inner shape its own radius.
- **Optical centring of pill buttons: add radius x (1 - pi/4)**: UI tip: pill buttons look centred but are not. Centre the icon in the curve and add back radius x (1 - pi/4) at the round end because the curve visually eats space.
- **Scroll-triggered cursor-swarm section (use sparingly)**: Vendor demo of a landing page that builds itself section by section as the visitor scrolls, with a swarm of cursors drawing and typing; one Claude Code instruction and a script tag. Advice is to use it on one or two sections only.
- **Spotting and fixing AI-slop web design**: Vibe-coded sites look generic: telltale signs are three identical feature cards in a row and emoji icons. Fix: ask the model to critique and redo the layout with real-product patterns (varied card sizes, asymmetric/bento layouts, real visuals, no emoji icons) and re-score.
- **Style-line prompting for one-file HTML animations**: Keeping the task prompt identical and changing only a style line gives very different one-file HTML animations from Claude. The creator showed 12 styles, such as Delft Blue tiles, pixel art, chalkboard, comic book, paper cut, 80s neon, blueprint, watercolor, Van Gogh, origami, VHS.
- **Three-layer tinted box-shadow**: A single grey blur shadow looks dirty. Stack a 1px ring, a tight contact shadow and a soft ambient shadow with negative spread, tint them with a deep shade of the background and grow all three on hover.
- **Tooltip delay: about 500 ms first, then instant for neighbours**: UX tip: delay a tooltip about 500 ms on first hover so passing the mouse shows nothing, then show later tooltips instantly while one is open.
- **Undo toast instead of an "Are you sure?" dialog**: UX tip: confirmation dialogs get clicked through unread. Delete immediately and show a toast with Undo for a few seconds; keep real confirmation only for weighty actions such as deleting an account.

## Game dev

- **ArtStation**: Artist portfolio/inspiration site. ([link](https://www.artstation.com))
- **Bullet-impact particles and a dynamic crosshair in Godot**: Showcase of bullet-impact particle effects and a dynamically updated crosshair in a low-poly Godot shooter. Shows the result only, no how-to.
- **CG Channel**: CG industry news site.
- **Claude Code refuses to recreate specific existing games**: Claude Code with Opus 5.5 reportedly has prompt sentences telling it not to build a recreation of a specific existing game, even renamed. Original games and genre games are allowed, and reportedly there is no setting to disable it. Design original mechanics when vibe-coding games.
- **Fake cloth instead of simulating it**: Game-dev principle: many games fake cloth rather than simulate it, keeping objects solid or partly animated to cut per-frame cost. Rule: simulate what needs to move, fake what doesn't.
- **Free character animation site (name garbled, likely Mixamo)**: Free character animations.
- **Hidden tricks that make games feel good**: Game-feel tricks: Fallout 3 'Broken Steel' train is an engine object ridden by a hidden character; loading screens hidden as elevator rides; coyote time (jump just after leaving a ledge, as in Celeste) and jump buffering as forgiveness windows in platformers.
- **Poly Haven**: Free textures, HDRIs and models. ([link](https://polyhaven.com))
- **Unity: copy a component in Play mode, paste its values after exit**: 2017 Unity tip: to keep changes made during Play mode, use Copy Component while playing, then Paste Component Values in edit mode. Works one component at a time. ([link](https://github.com/inkle/Unity-Save-Play-Mode-Changes) [link2](https://discussions.unity.com/t/copy-play-mode-values-to-scene/842841))
- **Unity: hold Ctrl (Cmd on macOS) while dragging a gizmo to snap**: 2017 Unity tip: with incremental snapping off, hold Ctrl (Cmd on macOS) while dragging a transform gizmo to move, rotate or scale by the snap increment. ([link](https://docs.unity3d.com/Manual/GridSnapping.html))
- **Unity: lock the Inspector, then multi-drag into an array field**: 2017 Unity tip: lock the Inspector window, select many objects and drag them all at once into an array or list field instead of one by one. ([link](https://docs.unity3d.com/Manual/InspectorOptions.html))
