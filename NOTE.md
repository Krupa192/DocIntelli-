# What would I change if this needed to process 1000 documents/day with a human reviewing only flagged ones?

**Reliability & consistency of extraction**
- Move from a single "extract everything" prompt per doc type to a **schema-validated
  extraction call** (e.g. Gemini's structured output / function-calling with a strict
  JSON schema, or Pydantic validation on the response) so malformed JSON never silently
  becomes a bad record. Add automatic retry-with-backoff on parse failures instead of
  surfacing them as a flag.
- Add a **confidence score per field**, not just per document, so review effort can be
  targeted at the specific uncertain fields rather than re-checking the whole document.
- Introduce **golden-set regression testing**: a small labeled set of real (redacted)
  documents per type, run nightly against the current prompt/model to catch drift when
  Google updates the model.

**Architecture for scale**
- Move from synchronous request/response to an **async job queue** (e.g. Celery/RQ +
  Redis, or a managed queue like SQS/Cloud Tasks). Upload returns a `job_id`
  immediately; a pool of workers processes documents; the UI polls or gets a webhook.
  1000/day (~1/min average, but bursty) is trivial for a queue but a bad fit for
  synchronous HTTP calls blocking on a 5–15s vision API round trip.
- Replace the in-memory `DOCS` dict with a real datastore (Postgres for structured
  fields + flags, S3/GCS for original files) so state survives restarts and multiple
  workers can share it.
- Add **idempotency keys** and dedup on file hash, since bulk-uploaded/scanned batches
  often contain accidental duplicates.

**Human-in-the-loop review workflow**
- Build an actual **review queue UI**: only `Needs Review` and `Rejected` docs surface
  to reviewers, sorted by flag severity/age; `Approved` docs flow straight through.
  This is the core lever for scaling — reviewer time should scale with the *flag rate*,
  not total volume.
- Track **reviewer decisions as feedback data** (approved anyway / actually rejected /
  corrected field value) and feed it back into prompt tuning or a fine-tuned smaller
  model over time, so the flag rate (and therefore human load) trends down.
- Add audit logging: who reviewed what, what was changed, timestamped — needed for
  compliance in a verification pipeline.

**Cost & performance**
- Batch classification + extraction into a **single model call** where possible
  (currently two calls per doc) to cut latency and cost roughly in half, using
  function-calling to get both classification and fields in one structured response.
- Cache/reuse the rasterized PDF page and avoid re-uploading large images to the model
  more than once.
- Consider a **cheaper/faster model for classification** (e.g. a smaller model or even
  a lightweight classifier trained on your own doc types) and reserve the stronger
  vision model for extraction, since classification is a simpler task.
- Add rate-limit-aware queuing and a fallback provider (e.g. fall back to a second
  vision model) so a provider outage doesn't stall the whole pipeline.

**Monitoring**
- Dashboards on: documents/day by type, flag rate by type, Approved/Needs Review/
  Rejected distribution, average reviewer turnaround, and extraction error rate —
  so degradation (e.g. a model update changing output format) is caught immediately
  rather than discovered by a downstream customer complaint.
