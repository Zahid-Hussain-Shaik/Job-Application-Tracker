def create_application(client, auth_headers, **overrides):
    payload = {
        "company_name": "OpenAI",
        "role": "Backend Engineer",
        "job_link": "https://example.com/jobs/backend",
        "location": "Remote",
        "salary": "120000.00",
        "status": "applied",
        "notes": "Referral submitted",
        "applied_date": "2026-05-01",
        "follow_up_date": "2026-05-10",
    }
    payload.update(overrides)
    return client.post("/api/v1/applications", json=payload, headers=auth_headers)


def test_user_can_create_update_and_delete_application(client, auth_headers):
    created = create_application(client, auth_headers)

    assert created.status_code == 201
    application_id = created.json()["id"]
    assert created.json()["company_name"] == "OpenAI"

    updated = client.patch(
        f"/api/v1/applications/{application_id}",
        json={"status": "interview", "notes": "Phone screen scheduled"},
        headers=auth_headers,
    )

    assert updated.status_code == 200
    assert updated.json()["status"] == "interview"

    deleted = client.delete(f"/api/v1/applications/{application_id}", headers=auth_headers)
    assert deleted.status_code == 204

    missing = client.get(f"/api/v1/applications/{application_id}", headers=auth_headers)
    assert missing.status_code == 404


def test_list_supports_search_filter_pagination_and_sorting(client, auth_headers):
    create_application(client, auth_headers, company_name="OpenAI", role="Backend Engineer")
    create_application(
        client,
        auth_headers,
        company_name="Stripe",
        role="Platform Engineer",
        status="interview",
        applied_date="2026-04-15",
    )
    create_application(
        client,
        auth_headers,
        company_name="Atlassian",
        role="Frontend Engineer",
        status="rejected",
        applied_date="2026-03-20",
    )

    response = client.get(
        "/api/v1/applications",
        params={
            "search": "engineer",
            "status": "interview",
            "page": 1,
            "size": 1,
            "sort_by": "company_name",
            "sort_order": "asc",
        },
        headers=auth_headers,
    )

    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 1
    assert body["pages"] == 1
    assert body["items"][0]["company_name"] == "Stripe"

