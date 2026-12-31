from typing import Any

from django.test import TestCase


class PortfolioApiTests(TestCase):
    def get_response(self, path: str, params: dict[str, str] | None = None) -> Any:
        return self.client.get(path, params or {})

    def get_json(self, path: str, params: dict[str, str] | None = None) -> Any:
        return self.get_response(path, params).json()

    def test_skills_and_related_work(self):
        profile = self.get_json("/api/profile/")
        self.assertIn("C++", profile["additionalSkills"])
        self.assertIn("C#", profile["experience"][0]["skills"])
        projects = self.get_json("/api/projects/")
        mapped = {skill for item in projects + profile["experience"] for skill in item["skills"]}
        self.assertFalse(mapped.intersection(profile["additionalSkills"]))
        self.assertEqual(profile["technicalSkills"], sorted(mapped.union(profile["additionalSkills"]), key=str.casefold))
        group_items = {skill for group in profile["skillGroups"] for skill in group["items"]}
        self.assertTrue(group_items.issubset(mapped))
        self.assertIn("SQLite", group_items)
        self.assertIn("GitHub", group_items)
        self.assertIn("Java", group_items)
        self.assertIn("Spring Boot", group_items)
        for term, slug in [
            ("Spring Boot", "seatrush"),
            ("Playwright", "seatrush"),
            ("MiniLM", "seatrush"),
            ("Flyway", "seatrush"),
            ("MapLibre", "weather-routing"),
            ("Playwright", "weather-routing"),
            ("postman", "fuel-route"),
            ("OpenCV", "conveyor-monitor"),
            ("RAG", "scheme-search"),
            ("48,000", "freight-rates"),
        ]:
            matches = self.get_json("/api/projects/", {"q": term})
            self.assertIn(slug, [item["slug"] for item in matches])

    def test_profile(self):
        profile = self.get_json("/api/profile/")
        self.assertEqual(profile["name"], "Bhagawat Karhale")
        self.assertEqual(profile["role"], "AI/ML & Full-Stack Engineer")
        self.assertEqual(profile["email"], "bhagawatkarhale14@gmail.com")
        self.assertTrue(profile["availability"])
        self.assertTrue(profile["location"])
        self.assertEqual(len(profile["skills"]), 3)
        self.assertEqual(len(profile["skillGroups"]), 3)
        self.assertIn("Computer Science", profile["education"]["degree"])
        self.assertEqual(profile["education"]["url"], "https://www.rgipt.ac.in/")
        self.assertIn("Institute of National Importance", profile["education"]["note"])
        self.assertEqual(len({item["url"] for item in profile["certifications"]}), 3)
        self.assertTrue(all(item.get("kind") for item in profile["certifications"]))
        self.assertEqual([job["company"] for job in profile["experience"]], ["Baker Hughes", "123 of AI", "Prodigal AI"])
        self.assertTrue(all(job.get("summary") for job in profile["experience"]))

    def test_resume_is_downloadable_pdf(self):
        response = self.get_response("/api/resume/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/pdf")
        self.assertEqual(response["Content-Disposition"], 'attachment; filename="Bhagawat-Karhale-Resume.pdf"')
        pdf = b"".join(response.streaming_content)
        self.assertTrue(pdf.startswith(b"%PDF-"))
        self.assertEqual(len(pdf), int(response["Content-Length"]))

    def test_health_endpoint(self):
        response = self.get_response("/api/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_search_stack_and_empty_results(self):
        self.assertEqual(len(self.get_json("/api/projects/")), 12)
        results = self.get_json("/api/projects/", {"q": " chroMA "})
        self.assertEqual([project["slug"] for project in results], ["scheme-search"])
        self.assertEqual(self.get_json("/api/projects/", {"q": "zzz"}), [])

    def test_detail_and_missing_slug(self):
        project = self.get_json("/api/projects/label-reader/")
        self.assertIn("Florence-2", project["approach"])
        seatrush = self.get_json("/api/projects/seatrush/")
        self.assertEqual(seatrush["demo_url"], "https://seatrush-69qi.onrender.com/")
        self.assertIsNotNone(seatrush["contribution_details"])
        self.assertEqual(self.get_response("/api/projects/missing/").status_code, 404)

    def test_catalog_is_read_only(self):
        response: Any = self.client.post("/api/projects/", {"title": "test"})
        self.assertEqual(response.status_code, 405)

    def test_each_case_study_has_metadata_pipeline_and_highlights(self):
        summaries = self.get_json("/api/projects/")
        self.assertEqual([p["slug"] for p in summaries[:4]], ["seatrush", "weather-routing", "support-agent", "label-reader"])
        featured = [p["slug"] for p in summaries if p["featured"]]
        self.assertEqual(featured, ["seatrush", "weather-routing", "support-agent", "fuel-route", "freight-rates", "atlas"])
        by_slug = {p["slug"]: p for p in summaries}
        self.assertEqual(by_slug["freight-rates"]["repository"], "https://github.com/Bhagawat8/Freight-Rate-Prediction-Challenge")
        self.assertEqual(by_slug["conveyor-monitor"]["title"], "Edge Conveyor Speed & Count Monitor")
        self.assertEqual(by_slug["weather-routing"]["demo_url"], "https://weather-routing-web.onrender.com")
        self.assertIn("backend", by_slug["seatrush"]["topics"])
        self.assertIn("ml", by_slug["seatrush"]["topics"])
        self.assertEqual(by_slug["seatrush"]["demo_url"], "https://seatrush-69qi.onrender.com/")
        self.assertIn("ml", by_slug["support-agent"]["topics"])
        self.assertIn("backend", by_slug["support-agent"]["topics"])
        self.assertIn("ml", by_slug["atlas"]["topics"])
        for summary in summaries:
            with self.subTest(project=summary["slug"]):
                self.assertTrue(summary["outcome"])
                self.assertTrue(set(summary["topics"]).issubset({"backend", "ml", "algorithms"}))
                self.assertTrue(summary["topics"])
                detail = self.get_json(f"/api/projects/{summary['slug']}/")
                self.assertIn(len(set(detail["highlights"])), (5, 6))
                self.assertGreaterEqual(len(detail["pipeline"]), 4)
                self.assertTrue(detail["repository"].startswith("https://github.com/Bhagawat8/"))
