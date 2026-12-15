from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.fmcsa_client import CarrierFeedApiError, call_tool, display_error


class GetFeedStatsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("get_feed_stats", {}, api_key)
        except CarrierFeedApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        summary = (
            f"FMCSA CarrierFeed tracks {data.get('carriers_tracked', 0)} carriers across "
            f"{data.get('states_covered', 0)} states: {data.get('recent_24h', 0)} added in the last 24h, "
            f"{data.get('recent_7d', 0)} in the last 7 days, latest authority date {data.get('latest_add_date', '')}."
        )
        yield self.create_json_message(data)
        yield self.create_text_message(summary)
