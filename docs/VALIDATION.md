# Validation

Checked December 2, 2026.

- The four approved header SVGs are byte-identical to the locked header exports.
- All 28 SVG variants were parsed and rasterized: wide assets at 736 pixels,
  phone assets at 320 pixels. Representative dark, light, and phone layouts were
  inspected for text clipping, alignment, and legibility.
- SVG references resolve internally; there are no external font/image dependencies
  or scripts inside the SVG assets.
- GitHub's live Markdown API rendered the final README and retained seven
  picture elements, four independent project-card links, and three details
  sections.
- Five activity boundary tests passed: filtering, pagination, failure retention,
  unchanged data, and missing visibility metadata.
- Repeating the renderer without input changes produced no changed files.
- A separate review checked workflow staging/failure semantics, locked headers,
  scope labels, and phone layouts. Its setup/scope findings were corrected.

The Actions workflow is configured but has not run in a hosted profile repository.
Live GitHub profile presentation and image animation remain deployment checks.
