from pydantic import BaseModel, Field


class NetworkEvent(BaseModel):

    event_id: int

    device_id: str

    login_hour: int = Field(
        ge=0,
        le=23,
        description="Hour of login from 0 to 23"
    )

    session_duration_min: float = Field(
        ge=0,
        description="Session duration in minutes"
    )

    data_usage_mb: float = Field(
        ge=0,
        description="Data usage in megabytes"
    )

    failed_auth_count: int = Field(
        ge=0,
        description="Number of failed authentication attempts"
    )
    