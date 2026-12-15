from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.fmcsa_client import CarrierFeedApiError, call_tool, clean_int, display_error


class ListStatesCoverageTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        top_n = clean_int(tool_parameters.get("top_n"), 51, 1, 51)
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("list_states_coverage", {"top_n": top_n}, api_key)
        except CarrierFeedApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        states = data.get("states") or []
        lines = [f"FMCSA CarrierFeed covers {data.get('total_states_tracked', len(states))} states and DC."]
        for row in states[:10]:
            lines.append(f"- {row.get('state_code', '')}: {row.get('carriers', 0)} carriers")
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
