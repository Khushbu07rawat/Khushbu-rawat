from __future__ import annotations

import os
import tempfile
from pathlib import Path

# Configure isolated database and upload directory before importing app modules.
_TMP_DIR = Path(tempfile.mkdtemp(prefix="prepzyra_test_"))
os.environ["DATABASE_URL"] = f"sqlite:///{_TMP_DIR / 'test.db'}"
os.environ["UPLOAD_DIR"] = str(_TMP_DIR / "uploads")
os.environ["SECRET_KEY"] = "test-secret-key"

from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402


def _auth_headers(client: TestClient, email: str = "vani@example.com") -> dict[str, str]:
    resp = client.post(
        "/api/v1/auth/register",
        json={"name": "Vani", "email": email, "password": "password123"},
    )
    assert resp.status_code == 201, resp.text
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_full_backend_flow() -> None:
    with TestClient(app) as client:
        # 1. Health
        assert client.get("/health").json() == {"status": "ok"}

        # 2. Auth register, duplicate, login
        headers = _auth_headers(client, "vani@example.com")
        dup = client.post(
            "/api/v1/auth/register",
            json={"name": "Vani", "email": "vani@example.com", "password": "password123"},
        )
        assert dup.status_code == 409
        assert dup.json()["error"]["code"] == "email_already_registered"

        bad_login = client.post(
            "/api/v1/auth/login",
            json={"email": "vani@example.com", "password": "wrong"},
        )
        assert bad_login.status_code == 401
        assert bad_login.json()["error"]["code"] == "invalid_credentials"

        good_login = client.post(
            "/api/v1/auth/login",
            json={"email": "vani@example.com", "password": "password123"},
        )
        assert good_login.status_code == 200

        # 3. Profile
        me = client.get("/api/v1/me", headers=headers)
        assert me.status_code == 200
        assert me.json()["email"] == "vani@example.com"

        me_patch = client.patch(
            "/api/v1/me",
            headers=headers,
            json={"college": "ABC Engineering", "semester": 5},
        )
        assert me_patch.status_code == 200
        assert me_patch.json()["semester"] == 5

        bad_sem = client.patch("/api/v1/me", headers=headers, json={"semester": 99})
        assert bad_sem.status_code == 422

        # 4. Subjects CRUD & ownership isolation
        subj_resp = client.post(
            "/api/v1/subjects",
            headers=headers,
            json={"name": "Data Structures"},
        )
        assert subj_resp.status_code == 201
        subject_id = subj_resp.json()["id"]

        other_headers = _auth_headers(client, "other@example.com")
        assert client.get(f"/api/v1/subjects/{subject_id}", headers=other_headers).status_code == 404

        # 5. Document upload (notes + PYQ) and processing
        notes_content = (
            b"Binary search works on a sorted array by dividing the search interval in half.\n"
            b"Time complexity of binary search is O(log n).\n"
            b"Trees and graphs are fundamental non-linear data structures.\n"
        )
        up_notes = client.post(
            "/api/v1/documents",
            headers=headers,
            data={"subject_id": subject_id, "document_type": "notes"},
            files={"file": ("DSA_Notes.txt", notes_content, "text/plain")},
        )
        assert up_notes.status_code == 202
        notes_id = up_notes.json()["id"]

        doc_detail = client.get(f"/api/v1/documents/{notes_id}", headers=headers)
        assert doc_detail.status_code == 200
        assert doc_detail.json()["status"] == "ready"
        assert doc_detail.json()["chunk_count"] >= 1

        dl = client.get(f"/api/v1/documents/{notes_id}/file", headers=headers)
        assert dl.status_code == 200
        assert b"Binary search" in dl.content

        bad_type = client.post(
            "/api/v1/documents",
            headers=headers,
            data={"subject_id": subject_id, "document_type": "notes"},
            files={"file": ("malware.exe", b"mz", "application/octet-stream")},
        )
        assert bad_type.status_code == 415

        pyq_content = (
            b"2023 Examination Paper\n"
            b"Q1. Explain binary search with an example. (5 marks)\n"
            b"Q2. Explain binary search trees and traversal. (10 marks)\n"
        )
        up_pyq = client.post(
            "/api/v1/documents",
            headers=headers,
            data={"subject_id": subject_id, "document_type": "pyq"},
            files={"file": ("DSA_2023_PYQ.txt", pyq_content, "text/plain")},
        )
        assert up_pyq.status_code == 202

        # 6. Grounded Q&A
        q_resp = client.post(
            "/api/v1/questions",
            headers=headers,
            json={
                "subject_id": subject_id,
                "question": "Explain binary search",
                "answer_format": "brief",
            },
        )
        assert q_resp.status_code == 200
        q_data = q_resp.json()
        assert q_data["status"] == "answered"
        assert len(q_data["citations"]) >= 1
        assert "binary search" in q_data["answer"].lower()

        q_miss = client.post(
            "/api/v1/questions",
            headers=headers,
            json={
                "subject_id": subject_id,
                "question": "Explain quantum thermodynamics entanglement",
                "answer_format": "brief",
            },
        )
        assert q_miss.status_code == 200
        assert q_miss.json()["status"] == "not_found"
        assert q_miss.json()["citations"] == []

        # 7. Dashboard summary
        dash = client.get("/api/v1/dashboard/summary", headers=headers)
        assert dash.status_code == 200
        assert dash.json()["counts"]["subjects"] == 1
        assert dash.json()["counts"]["study_materials"] == 1
        assert dash.json()["counts"]["pyqs_analyzed"] == 1

        # 8. PYQ analysis & important topics
        pyq_analysis = client.get(
            f"/api/v1/subjects/{subject_id}/pyq-analysis", headers=headers
        )
        assert pyq_analysis.status_code == 200
        assert pyq_analysis.json()["papers_analyzed"] == 1
        assert 2023 in pyq_analysis.json()["years"]

        imp = client.get("/api/v1/important-topics", headers=headers)
        assert imp.status_code == 200
        assert imp.json()["total"] >= 1

        # 9. Study plan
        plan = client.get("/api/v1/study-plan?period=this_week", headers=headers)
        assert plan.status_code == 200
        items = plan.json()["items"]
        assert len(items) >= 1
        item_id = items[0]["id"]

        patched = client.patch(
            f"/api/v1/study-plan/items/{item_id}",
            headers=headers,
            json={"completed": True},
        )
        assert patched.status_code == 200
        assert patched.json()["completed"] is True

        # 10. Cleanup delete
        assert client.delete(f"/api/v1/documents/{notes_id}", headers=headers).status_code == 204
        assert client.delete(f"/api/v1/subjects/{subject_id}", headers=headers).status_code == 204
