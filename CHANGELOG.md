# Changelog

All notable changes to aiglitch-check will be documented in this file.

## [0.1.0] - 2026-12-24

### Added

- Initial release: frame sampling with ffmpeg, a contact-sheet builder,
  and a per-checkpoint glitch checklist (hands, feet/shoes, contact
  points, face stability, text/logos, background continuity).
- CLI `aiglitch-check` with an `--every` sampling interval; outputs go
  to `glitch-check-out/` (sampled frames, `contact-sheet.jpg`,
  `checklist.md`).

### Fixed

- Install instructions: the package is not published on PyPI. Install
  from GitHub instead:
  `pip install git+https://github.com/wangf271-cloud/aiglitch-check.git`

## Status

Actively maintained. The Codex for Open Source application submitted on
2026-12-24 is awaiting review; the result will come by email.
