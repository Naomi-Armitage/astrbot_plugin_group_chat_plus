"""
Compatibility shim for legacy private chat session guard imports.
"""

from .private_chat_session_guard import (
    emit_plugin_metadata,
    guard_session,
    sample_guard,
)

__all__ = ["emit_plugin_metadata", "guard_session", "sample_guard"]
