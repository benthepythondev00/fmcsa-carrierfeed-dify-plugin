from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.fmcsa_client import CarrierFeedApiError, call_tool, display_error


class GetStateCarrierSummaryTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        state = str(tool_parameters.get("state") or "").strip()
        if not state:
            yield self.create_text_message("Error: a US state code or name is required.")
            return
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("get_state_carrier_summary", {"state": state}, api_key)
        except CarrierFeedApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        summary = (
            f"{data.get('state_name', data.get('state_code', state))}: "
            f"{data.get('total_carriers', 0)} newly authorized carriers, "
            f"{data.get('total_power_units', 0)} power units, {data.get('total_drivers', 0)} drivers, "
            f"phone fill {data.get('phone_fill_pct', 0)}%, email fill {data.get('email_fill_pct', 0)}%, "
            f"latest authority date {data.get('latest_add_date', '')}."
        )
        yield self.create_json_message(data)
        yield self.create_text_message(summary)
