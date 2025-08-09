import io
import json

# Adjust these if your routes differ
REGISTER_URL = "/auth/register"
LOGIN_URL = "/auth/login"
UPLOAD_URL = "/files/upload"
LIST_FILES_URL = "/files"
DOWNLOAD_URL_FMT = "/files/{file_id}/download"

EMAIL = "tester@example.com"
PASSWORD = "Password123!"


def test_register_login_upload_list_download(client):
    # Register
    r = client.post(
        REGISTER_URL,
        json={"email": EMAIL, "password": PASSWORD},
    )
    assert r.status_code in (200, 201), r.text

    # Login
    r = client.post(
        LOGIN_URL,
        json={"email": EMAIL, "password": PASSWORD},
    )
    assert r.status_code == 200, r.text
    data = r.json()
    assert "access_token" in data, data
    token = data["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Upload (text file)
    content = io.BytesIO(b"hello from pytest")
    files = {"file": ("hello.txt", content, "text/plain")}
    r = client.post(UPLOAD_URL, headers=headers, files=files)
    assert r.status_code in (200, 201), r.text
    upload_resp = r.json()

    # List files
    r = client.get(LIST_FILES_URL, headers=headers)
    assert r.status_code == 200, r.text
    files_list = r.json()
    assert isinstance(files_list, list)
    assert len(files_list) >= 1

    # Determine file_id
    file_id = None
    # Prefer id from upload response if present
    if isinstance(upload_resp, dict):
        file_id = upload_resp.get("id") or upload_resp.get("file_id")
    # Otherwise try from list
    if not file_id and files_list:
        file_id = files_list[0].get("id") or files_list[0].get("file_id")

    assert file_id is not None, "Could not resolve file_id from API responses. Update test to match your schema."

    # Download
    r = client.get(DOWNLOAD_URL_FMT.format(file_id=file_id), headers=headers)
    assert r.status_code == 200, r.text
    assert r.content, "Downloaded content empty"