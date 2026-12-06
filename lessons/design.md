# Design: lessons and techniques

> Entries come from Instagram reels and the public web. **verified** = checked against the project's own page or repo; **creator's claim** = repeated from the creator or vendor, not checked; finance, law, tax, crypto and health items are claims only and not advice. Not affiliated with any listed project.


## Image, graphic & brand design

- **Canva Blend Image text-through-photo technique**: Technique for a text-through-photo effect in Canva. Make white text, download it as an image, upload it with a photo, open Apps then Blend Image, pick text first and photo second, then tune scale, offset and rotation. ([reel](https://www.instagram.com/reel/DaYK4pysjr-/))
- **Font pairings for video and design**: Font pairing advice: pair a strong heavy title font with a calm soft body font. Examples include SF Pro Black with SF Pro, DM Sans Black with SF Pro, and a Bebas-style display with a regular body. ([reel](https://www.instagram.com/reel/DezRiTjtUC-/))

## Web & app design

- **20 principles of UX and animation**: Reference list of 12 Disney animation principles plus UX laws (Hick, Miller, Doherty, Postel, Jakob, Pareto), with UI uses such as springy button presses, ease-in-out, 100-300 ms feedback timing and 44-48 px tap targets. ([link](https://lawsofux.com))
- **Do not use emojis as UI icons**: Web design rule: emojis render differently on iPhone, Android and Windows and cannot match a brand, so use one icon library everywhere instead. Emojis are fine in chat and user content. Audit with rg to find leftover emojis. ([reel](https://www.instagram.com/reel/DgI8tAqDNNJ/))
- **Fix the website before buying more ads**: Claim that if visits rise but enquiries stay at zero, fix the site first with three checks: clarity within 5 seconds, an obvious next action and visible trust signals. ([reel](https://instagram.com/reel/DfEsXf6IObt/))
- **Name a UI design style in AI coding prompts**: Technique: name a UI style explicitly in prompts to Cursor, Claude, Lovable or Bolt to steer the look. Ten styles listed including Glassmorphism, Brutalism, Liquid Glass and Bento Grid.
- **Nested border-radius rule**: A UI rule for rounded corners: inner radius equals outer radius minus padding, also minus border width. Once padding passes about 24px, give the inner shape its own radius.
- **Spotting and fixing AI-slop web design**: Vibe-coded sites look generic: telltale signs are three identical feature cards in a row and emoji icons. Fix: ask the model to critique and redo the layout with real-product patterns (varied card sizes, asymmetric/bento layouts, real visuals, no emoji icons) and re-score.
- **Style-line prompting for one-file HTML animations**: Keeping the task prompt identical and changing only a style line gives very different one-file HTML animations from Claude. The creator showed 12 styles, such as Delft Blue tiles, pixel art, chalkboard, comic book, paper cut, 80s neon, blueprint, watercolor, Van Gogh, origami, VHS.

## Game dev

- **Claude Code refuses to recreate specific existing games**: Claude Code with Opus 5.5 reportedly has prompt sentences telling it not to build a recreation of a specific existing game, even renamed. Original games and genre games are allowed, and reportedly there is no setting to disable it. Design original mechanics when vibe-coding games. ([reel](https://www.instagram.com/reel/DfPiJtRCRZT/))
- **Fake cloth instead of simulating it**: Game-dev principle: many games fake cloth rather than simulate it, keeping objects solid or partly animated to cut per-frame cost. Rule: simulate what needs to move, fake what doesn't.
- **Hidden tricks that make games feel good**: Game-feel tricks: Fallout 3 'Broken Steel' train is an engine object ridden by a hidden character; loading screens hidden as elevator rides; coyote time (jump just after leaving a ledge, as in Celeste) and jump buffering as forgiveness windows in platformers.
