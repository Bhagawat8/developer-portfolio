FEATURED_CONTRIBUTIONS = {
    "support-agent": {
        "contribution": (
            "I designed the LangGraph workflow, implemented the refund rules in Python, and built "
            "the React and FastAPI dashboard that shows tool calls, decisions, and escalations. "
            "Keeping refund limits and return windows in code made policy decisions predictable "
            "even when the model generated the customer reply."
        ),
        "verification_label": "How I tested it",
        "verification": (
            "I ran a batch of 20 sample tickets with simulated API failures. The repository’s "
            "unit tests cover refund eligibility, isolation between concurrent tickets, and "
            "policy retrieval. The batch used sample data and simulated failures."
        ),
    },
    "fuel-route": {
        "contribution": (
            "I implemented the fuel-stop optimizer, prepared station coordinates offline, and built "
            "the Django REST endpoint and Leaflet map. I kept the optimizer independent of Django "
            "so I could test whether each planned stop was reachable on the fuel already in the tank."
        ),
        "verification_label": "How I tested it",
        "verification": (
            "The repository documents 18 unit and integration tests covering the optimizer, "
            "station data loading, routing, caching, and API responses. The Postman collection "
            "lets a reviewer run a sample route and inspect its itemized costs and map. Estimates "
            "use a fixed 500-mile range, 10 miles per gallon, and the supplied station prices."
        ),
    },
    "freight-rates": {
        "contribution": (
            "I audited 48,000 labeled shipments, removed a quote feature whose relationship to "
            "price changed across months, and combined a Ridge model for the time trend with "
            "LightGBM for shipment and route effects."
        ),
        "verification_label": "How I evaluated it",
        "verification": (
            "In an August comparison, a model with the quote feature had a mean absolute error "
            "of $99.30. Removing that feature reduced it to $63.56. The final model averaged "
            "$42.75 in absolute error on the September–October holdout and $37.97 on unseen "
            "cities. The 12,000 November–December loads were unlabeled, so their predictions "
            "have no reported error score."
        ),
    },
    "atlas": {
        "contribution": (
            "I moved PDF parsing and embedding to a Redis-backed worker, kept page numbers "
            "attached to text chunks, and connected streamed FastAPI answers to a React PDF "
            "preview. I added local passage matching as a fallback when the model provider "
            "is unavailable or rate-limits requests."
        ),
        "verification_label": "How to verify it",
        "verification": (
            "Run the repository locally with a sample PDF. Ask about a fact on a known page, "
            "then open the citation and compare the answer with that passage. This walkthrough "
            "checks the citation flow for one document."
        ),
    },
}
