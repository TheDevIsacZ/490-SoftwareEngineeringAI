"""Response schema for the application version endpoint."""

from pydantic import BaseModel


class VersionResponse(BaseModel):
    """The current application API version."""

    version: str
