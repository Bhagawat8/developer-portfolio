from django.test import TestCase


class PortfolioApiTests(TestCase):
    def test_skills_and_related_work(self):
        profile = self.client.get("/api/profile/").json()
        self.assertIn("C++", profile["additionalSkills"])
        self.assertIn("C#", profile["experience"][0]["skills"])
        projects = self.client.get("/api/projects/").json()
        mapped = {skill for item in projects + profile["experience"] for skill in item["skills"]}
        self.assertFalse(mapped.intersection(profile["additionalSkills"]))
        self.assertEqual(profile["technicalSkills"], sorted(mapped.union(profile["additionalSkills"]), key=str.casefold))
        for term, slug in [("postman", "fuel-route"), ("OpenCV", "conveyor-monitor"), ("RAG", "scheme-search")]:
            matches = self.client.get("/api/projects/", {"q": term}).json()
            self.assertIn(slug, [item["slug"] for item in matches])

    def test_profile(self):
        profile = self.client.get("/api/profile/").json()
        self.assertEqual(profile["name"], "Bhagawat Karhale")
        self.assertEqual(len(profile["skills"]), 3)
        self.assertIn("Computer Science", profile["education"]["degree"])
        self.assertEqual(len({item["url"] for item in profile["certifications"]}), 3)
        self.assertEqual([job["company"] for job in profile["experience"]], ["Baker Hughes", "123 of AI", "Prodigal AI"])

    def test_resume_is_downloadable_pdf(self):
        response = self.client.get("/api/resume/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/pdf")
        self.assertEqual(response["Content-Disposition"], 'attachment; filename="Bhagawat-Karhale-Resume.pdf"')
        pdf = b"".join(response.streaming_content)
        self.assertTrue(pdf.startswith(b"%PDF-"))
        self.assertEqual(len(pdf), int(response["Content-Length"]))

    def test_search_stack_and_empty_results(self):
        self.assertEqual(len(self.client.get("/api/projects/").json()), 10)
        results = self.client.get("/api/projects/", {"q": " chroMA "}).json()
        self.assertEqual([project["slug"] for project in results], ["scheme-search"])
        self.assertEqual(self.client.get("/api/projects/", {"q": "zzz"}).json(), [])

    def test_detail_and_missing_slug(self):
        project = self.client.get("/api/projects/label-reader/").json()
        self.assertIn("Florence-2", project["approach"])
        self.assertEqual(self.client.get("/api/projects/missing/").status_code, 404)

    def test_catalog_is_read_only(self):
        self.assertEqual(self.client.post("/api/projects/", {"title": "test"}).status_code, 405)

    def test_each_case_study_has_source_and_five_or_six_highlights(self):
        summaries = self.client.get("/api/projects/").json()
        self.assertEqual([p["slug"] for p in summaries[:3]], ["support-agent", "label-reader", "fuel-route"])
        for summary in summaries:
            with self.subTest(project=summary["slug"]):
                detail = self.client.get(f"/api/projects/{summary['slug']}/").json()
                self.assertIn(len(set(detail["highlights"])), (5, 6))
                self.assertTrue(detail["repository"].startswith("https://github.com/Bhagawat8/"))
