from __future__ import annotations

from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class FmcsaCarrierFeedProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = str(credentials.get("api_key") or "").strip()
        if api_key and len(api_key) < 8:
            raise ToolProviderCredentialValidationError(
                "FMCSA CarrierFeed API keys are at least 8 characters. Leave the field blank for the public preview."
            )
