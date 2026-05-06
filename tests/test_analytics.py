from tests.test_applications import create_application


def test_analytics_summary_counts_statuses_and_months(client, auth_headers):
    create_application(
        client, auth_headers, company_name="A", status="interview", applied_date="2026-05-01"
    )
    create_application(
        client, auth_headers, company_name="B", status="rejected", applied_date="2026-05-02"
    )
    create_application(
        client, auth_headers, company_name="C", status="offer", applied_date="2026-04-01"
    )

    response = client.get("/api/v1/analytics/summary", headers=auth_headers)

    assert response.status_code == 200
    body = response.json()
    assert body["total_applications"] == 3
    assert body["interview_count"] == 1
    assert body["rejected_count"] == 1
    assert body["offers_count"] == 1
    assert body["monthly_statistics"] == [
        {"month": "2026-04", "total": 1},
        {"month": "2026-05", "total": 2},
    ]
