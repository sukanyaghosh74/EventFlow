from prometheus_client import start_http_server, Counter

event_ingest_counter = Counter("event_ingest_total", "Total events ingested")
event_error_counter = Counter("event_ingest_errors_total", "Total event ingest errors")

def setup_metrics():
    # Expose Prometheus metrics on port 8001
    start_http_server(8001)
