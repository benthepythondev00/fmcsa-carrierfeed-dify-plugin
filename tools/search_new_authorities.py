from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.fmcsa_client import CarrierFeedApiError, call_tool, clean_int, display_error


class SearchNewAuthoritiesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        arguments = {
            "state": str(tool_parameters.get("state") or "all").strip() or "all",
            "fleet_tier": str(tool_parameters.get("fleet_tier") or "all").strip() or "all",
            "cargo": str(tool_parameters.get("cargo") or "all").strip() or "all",
            "authority_class": str(tool_parameters.get("authority_class") or "all").strip() or "all",
            "days": clean_int(tool_parameters.get("days"), 30, 1, 365),
            "search": str(tool_parameters.get("search") or "").strip(),
            "limit": clean_int(tool_parameters.get("limit"), 10, 1, 100),
        }
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("search_new_authorities", arguments, api_key)
        except CarrierFeedApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        carriers = data.get("carriers") or []
        lines = [f"FMCSA CarrierFeed: found {data.get('count', len(carriers))} newly authorized carriers."]
        for row in carriers[:10]:
            lines.append(
                "- USDOT {dot} | {name} | {city}, {state} | {tier} | added {date}".format(
                    dot=row.get("dot_number", ""),
                    name=row.get("legal_name", ""),
                    city=row.get("phy_city", ""),
                    state=row.get("phy_state", ""),
                    tier=row.get("fleet_tier", ""),
                    date=row.get("add_date", ""),
                )
            )
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
