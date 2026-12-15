"""Minimal JSON-RPC client for the FMCSA CarrierFeed MCP endpoint (stdlib only)."""

from __future__ import annotations

import json
from typing import Any
from urllib import error, request

MCP_ENDPOINT = "https://fmcsa.listingrail.com/mcp"
REQUEST_TIMEOUT_SECONDS = 30


class CarrierFeedApiError(RuntimeError):
    """Raised when FMCSA CarrierFeed returns an error or an unusable response."""


def _decode_body(raw: bytes, content_type: str) -> dict[str, Any]:
    text = raw.decode("utf-8", errors="replace").strip()
    if "text/event-stream" in content_type or text.startswith("data:"):
        chunks = [line[5:].strip() for line in text.splitlines() if line.startswith("data:")]
        text = chunks[-1] if chunks else ""
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise CarrierFeedApiError("FMCSA CarrierFeed returned a non-JSON response.") from exc
    if not isinstance(payload, dict):
        raise CarrierFeedApiError("FMCSA CarrierFeed returned an unexpected response shape.")
    return payload


def _extract_result(payload: dict[str, Any]) -> dict[str, Any]:
    rpc_error = payload.get("error")
    if rpc_error:
        message = rpc_error.get("message") if isinstance(rpc_error, dict) else str(rpc_error)
        raise CarrierFeedApiError(f"FMCSA CarrierFeed error: {message}")

    result = payload.get("result")
    if not isinstance(result, dict):
        raise CarrierFeedApiError("FMCSA CarrierFeed response is missing a result object.")

    structured = result.get("structuredContent")
    if isinstance(structured, dict):
        data = structured
    else:
        content = result.get("content") or []
        text = ""
        if isinstance(content, list) and content and isinstance(content[0], dict):
            text = str(content[0].get("text") or "")
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise CarrierFeedApiError("FMCSA CarrierFeed tool result was not valid JSON.") from exc
        if not isinstance(data, dict):
            raise CarrierFeedApiError("FMCSA CarrierFeed tool result was not an object.")

    if result.get("isError") or data.get("error"):
        message = data.get("error") or "The FMCSA CarrierFeed API reported an error."
        raise CarrierFeedApiError(f"FMCSA CarrierFeed error: {message}")
    return data


def call_tool(tool_name: str, arguments: dict[str, Any], api_key: str = "") -> dict[str, Any]:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "fmcsa-carrierfeed-dify-plugin/0.1.0",
    }
    key = str(api_key or "").strip()
    if key:
        headers["X-API-Key"] = key

    req = request.Request(
        MCP_ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with request.urlopen(req, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            raw = response.read()
            content_type = response.headers.get("Content-Type", "")
    except error.HTTPError as exc:
        raise CarrierFeedApiError(
            f"FMCSA CarrierFeed HTTP {exc.code}. Check your API key or try again later."
        ) from exc
    except error.URLError as exc:
        raise CarrierFeedApiError(
            f"Could not reach FMCSA CarrierFeed: {getattr(exc, 'reason', 'network error')}"
        ) from exc
    except TimeoutError as exc:
        raise CarrierFeedApiError("FMCSA CarrierFeed timed out after 30 seconds.") from exc

    return _extract_result(_decode_body(raw, content_type))


def clean_int(value: Any, default: int, minimum: int, maximum: int) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        parsed = default
    return max(minimum, min(maximum, parsed))


def display_error(exc: Exception) -> str:
    return str(exc) if isinstance(exc, CarrierFeedApiError) else "FMCSA CarrierFeed request failed."
