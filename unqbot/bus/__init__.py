"""Message bus module for decoupled channel-agent communication."""

from unqbot.bus.events import InboundMessage, OutboundMessage
from unqbot.bus.queue import MessageBus

__all__ = ["MessageBus", "InboundMessage", "OutboundMessage"]
