Random notes while building:

- Keep CLI output minimal. Prefer symbols to verbose text.
- Consider a lock around file writes if we ever go multi-proc.
- Ratings are 0..10; maybe validate later.
- Tag normalization can be improved (lowercase + dedupe).

