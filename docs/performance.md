# Performance Notes

The containerized service is designed for sub-300ms P95 reads by using indexed campaign, channel, segment, and date columns; calculating aggregate KPIs with bounded campaign-level queries; and keeping agent analysis asynchronous-ready. In production, campaign metric materialization, Redis caching, and batched ingestion would reduce database pressure for 5M+ weekly events.
