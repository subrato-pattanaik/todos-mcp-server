"""Helper functions for the todos MCP server"""

import httpx


async def safe_request(method, url, **kwargs):
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            res = await client.request(method, url, **kwargs)

        # HTTP error
        if res.status_code >= 400:
            raise Exception(f"API error {res.status_code}: {res.text}")

        # JSON parse error
        try:
            return res.json()
        except Exception:
            raise Exception("Invalid JSON response")

    except httpx.ConnectError:
        raise Exception("Cannot connect to Todo API")

    except httpx.ReadTimeout:
        raise Exception("API timeout")

    except Exception as e:
        raise Exception(str(e))
