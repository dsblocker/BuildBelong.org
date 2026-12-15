# BuildBelong Worksheet Style Prompt

Use this prompt for every new or redesigned BuildBelong worksheet (Cooperative Learning handouts and any other student printable). The approved model is Handout 22, Conversation Café (`example-handout-22.jpg`). Its code is `worksheet-template.html` in this folder: copy it, swap in the content, and keep the CSS.

---

## The prompt

Design a one-page BuildBelong student worksheet for grades 6–12. It must look bold, confident and cool. It should feel like something a high schooler would pick up, never like an elementary handout. It prints on a **black and white laser printer**, so use pure black and white only.

**Build method**
- Build the page as HTML and CSS from `handouts/template/worksheet-template.html`. Render it to PDF and PNG with headless Chrome or Playwright from `http://localhost`, US Letter portrait, with print backgrounds on.
- Do not edit imported PDFs in Canva. The layers come in garbled, and the patched result looks sloppy.
- Load the fonts, never self-host them:
  - Adobe kit: `<link rel="stylesheet" href="https://use.typekit.net/tbd2qwc.css">`
  - Google Fonts: Rubik and Passion One.

**Page**
- US Letter, 8.5 × 11 in (816 × 1056 CSS px).
- Padding 0.42 in top, 0.5 in sides, 0.36 in bottom.
- One page only, with 16px gaps between blocks.
- Black (#000) and white only. Gray is allowed only for writing lines (#8a8a8a) and the title shadow (#7a7a7a).
- No color, gradients, photos or tinted fills.

**Fonts**
- **Cafeteria 800** (the bold rounded sans from the Adobe kit) for:
  - the title
  - section labels
  - step titles
  - tile text
  - field labels
- **Rubik** for body text: 400–600, never below 15px (about 11pt). Use 900 for bold emphasis inside sentences.
- **Passion One 900** only for the big numerals inside step circles.
- **Never use a script font** (Trailmade or the brand-kit tagline script) anywhere in worksheet content. It is hard to read.

**Layout, top to bottom**
1. **Name / Date / Class row**, above the header:
   - Labels: Cafeteria 800, 17px, uppercase.
   - Write-in lines: 2.5px solid black underlines.
   - Width ratio 2.2 : 1 : 1.
2. **Header band:**
   - Solid black, 20px radius.
   - BuildBelong logo in grayscale inside a white chip with a black border and a white outer ring, tilted −4°.
   - Title in Cafeteria 800, about 64px, white, **Title Case** (never all caps), with a hard shadow `4px 4px 0 #7a7a7a`.
   - Optional subtitle: Cafeteria 800, 21px, uppercase, 1.5px letter-spacing.
   - No handout number in the header.
3. **Key rule strip** (when the structure has one):
   - Pill shape, 3px black border.
   - Black circle icon with a white "!".
   - Rubik 600, 15px, key words in Rubik 900.
4. **Content cards** (two columns, or one full-width):
   - 4px black border, 20px radius, hard shadow `7px 7px 0 #000`.
   - Section label: a black tag with white Cafeteria 800, 24px, uppercase text, rotated −2°.
   - **Steps:**
     - Number: 42px black circle with a white Passion One numeral.
     - Step title: Cafeteria 800, 18.5px, uppercase.
     - Detail: Rubik 15px.
     - A special step (such as open talk) can use an outlined circle and a small pill tag.
   - **Lists, norms and choices:** two-column tiles with a 3px border and 14px radius. Each tile has a black rounded check box with a white ✓ and Cafeteria 800, 16.5px, uppercase text. Tiles stretch to fill the card.
5. **Written-response box(es):**
   - Same card style, with a black tab label in Title Case (for example "Our Circle's Takeaway For The Class").
   - Fill the box with **gray ruled lines every 38px** (1.5px, #8a8a8a), and let the box fill the remaining page height.
   - Every place a student writes gets lines. Never leave a blank box.
6. **Footer:**
   - 2.5px black top rule, Rubik 11px.
   - Left: "**BuildBelong** Culture Kit · Cooperative Learning"
   - Right: "Goes with #N Structure Name · steps at buildbelong.org · Handout NN"
   - The handout number appears only here, in small text.

**Illustrations (street-art sticker style)**
- Objects and icons only:
  - no people
  - no faces on objects
  - no cartoon mascots
  - no realistic pen-and-ink scenes
- Pure black ink on white, thick bold outlines, with drips, sparkle stars, arrows and splatter dots. A white sticker border with a black outer edge.
- Size and placement:
  - Small accents, about 40–65px wide.
  - Inside the top-right corner of a card, tilted 7–9°.
  - Transparent background.
  - Never touching text, tile borders, card edges or writing lines.
- Use at most two per page.
- Generate them in Canva (`generate-image`) with this prompt, swapping in the objects:
  > Street-art sticker illustration in pure black ink on a pure white background, no gray, no color, no shading gradients — solid black and crisp white only so it prints perfectly on a black and white laser printer. [OBJECTS FOR THIS STRUCTURE], drawn with thick bold outlines. Graffiti and skate-deck energy: drips, bold sparkle stars, small arrows, splatter dots and a thick white sticker border with a black outer edge. Cool streetwear aesthetic for high schoolers, not cute, no faces on objects, no words, no letters.
- Get the full-size file: run `create-design` with the media as a reference, then `export-design` as PNG at 1000px. Crop it, convert it to grayscale, and flood-fill the outer white to transparent. Store it in `handouts/template/img/`.

**Copy rules**
- Title Case for the title and labels. Sentence case for instructions.
- Keep the structure's original wording. Don't invent steps or rules. If you add anything (such as a pill tag), flag it to Dan.
- If text doesn't fit, cut words. Never drop body text below 15px.

**Rejected — never do these**
- Cartoon or juvenile drawings, mascots, or smiling objects.
- Serious realistic ink illustrations.
- Script fonts on content.
- Any color.
- Oversized stickers, or stickers overlapping boxes.
- Writing boxes without lines.
- An all-caps title.
- A big handout-number tag.
- Thin, timid borders.

**Check before delivering**
- [ ] Open the rendered PNG and look at it. Confirm Cafeteria, Rubik and Passion One actually loaded.
- [ ] The page fits on one US Letter page.
- [ ] Nothing overlaps: stickers, tags, tiles, lines.
- [ ] The page is pure black and white, with gray only on lines and the shadow.
- [ ] The Name / Date / Class row is on top, and every writing area has ruled lines.
- [ ] The footer has the structure number, the site and the handout number.
