"""Helper functions for the todos MCP server"""

import json

import httpx


async def safe_request(method, url, **kwargs):
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            res = await client.request(method, url, **kwargs)

        if res.status_code >= 400:
            raise Exception(f"API error {res.status_code}: {res.text}")

        if res.status_code == 204:
            return None

        raw = res.text
        if not raw.strip():
            if method == "GET":
                return []
            return None

        try:
            return json.loads(raw)  # Just like json.parse(jsonstring)
        except json.JSONDecodeError as e:
            ct = res.headers.get("content-type", "")
            snippet = raw[:400].replace("\n", " ")
            raise Exception(
                f"Expected JSON from {url!r} (status {res.status_code}, "
                f"content-type {ct!r}), but body is not valid JSON. "
                f"Preview: {snippet!r}"
            ) from e

    except httpx.ConnectError:
        raise Exception("Cannot connect to Todo API")

    except httpx.ReadTimeout:
        raise Exception("API timeout")
