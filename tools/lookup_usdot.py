from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.fmcsa_client import CarrierFeedApiError, call_tool, display_error


class LookupUsdotTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        dot_number = str(tool_parameters.get("dot_number") or "").strip()
        if not dot_number:
            yield self.create_text_message("Error: a numeric USDOT number is required.")
            return
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("lookup_usdot", {"dot_number": dot_number}, api_key)
        except CarrierFeedApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        if not data.get("found"):
            yield self.create_json_message(data)
            yield self.create_text_message(str(data.get("message") or f"USDOT {dot_number} was not found."))
            return

        carrier = data.get("carrier") or {}
        summary = (
            f"USDOT {carrier.get('dot_number', dot_number)}: {carrier.get('legal_name', '')} | "
            f"{carrier.get('phy_city', '')}, {carrier.get('phy_state', '')} | "
            f"{carrier.get('fleet_tier', '')} | power units {carrier.get('power_units', 0)} | "
            f"authority added {carrier.get('add_date', '')}"
        )
        yield self.create_json_message(data)
        yield self.create_text_message(summary)
