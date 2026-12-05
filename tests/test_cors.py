from django.test import SimpleTestCase


class ApiCorsTests(SimpleTestCase):
    api = "/api/v1/fuel-routes/"

    def test_frontend_can_preflight_json_post(self):
        for origin in ("https://spotter-frontend-tau.vercel.app", "https://example.com"):
            with self.subTest(origin=origin):
                response = self.client.options(
                    self.api,
                    headers={
                        "origin": origin,
                        "access-control-request-method": "POST",
                        "access-control-request-headers": "content-type",
                    },
                )
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response["Access-Control-Allow-Origin"], "*")
                self.assertIn("POST", response["Access-Control-Allow-Methods"])
                self.assertIn("content-type", response["Access-Control-Allow-Headers"])
                self.assertNotIn("Access-Control-Allow-Credentials", response)

    def test_api_errors_include_cors_but_home_does_not(self):
        headers = {"origin": "https://spotter-frontend-tau.vercel.app"}
        response = self.client.post(self.api, {}, content_type="application/json", headers=headers)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response["Access-Control-Allow-Origin"], "*")
        self.assertNotIn("Access-Control-Allow-Origin", self.client.get("/", headers=headers))
