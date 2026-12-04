"""Message responsible for deleting other messages."""

from typing import Any, Literal

from typing_extensions import override

from langchain_core.messages.base import BaseMessage


class RemoveMessage(BaseMessage):
    """Message responsible for deleting other messages."""

    type: Literal["remove"] = "remove"
    """The type of the message (used for serialization)."""

    def __init__(
        self,
        id: str,
        **kwargs: Any,
    ) -> None:
        """Create a RemoveMessage.

        Args:
            id: The ID of the message to remove.
            **kwargs: Additional fields to pass to the message.

        Raises:
            ValueError: If the 'content' field is passed in kwargs.

        """
        if kwargs.pop("content", None):
            msg = "RemoveMessage does not support 'content' field."
            raise ValueError(msg)

        super().__init__("", id=id, **kwargs)

    @override
    def __eq__(self, other: object) -> bool:
        """Compare removal messages, including the ID of the target message.

        Args:
            other: The object to compare with.

        Returns:
            Whether the messages are equal.
        """
        if isinstance(other, RemoveMessage) and self.id != other.id:
            return False
        return super().__eq__(other)

    __hash__ = None

    @classmethod
    def _lc_load_kwargs(cls, kwargs: dict[str, Any]) -> dict[str, Any]:
        """Leave a missing id missing: `RemoveMessage` requires one."""
        return kwargs
