import unittest

from service import job_view


class JobViewTest(unittest.TestCase):
    def test_status_flow(self):
        self.assertEqual(
            job_view({"id": "job-1", "status": " READY "}),
            {"id": "job-1", "status": "ready"},
        )


if __name__ == "__main__":
    unittest.main()
