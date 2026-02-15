from pydantic import BaseModel, Field


class ModerationResult(BaseModel):

    rationale: str = Field(description="Explanation of what was harmful and why")
    contains_pii: bool = Field(description="Whether the content contains any personally-identifiable information (PII)")
    is_unfriendly: bool = Field(description="Whether unfriendly tone or content was detected")
    is_unprofessional: bool = Field(description="Whether unprofessional tone or content was detected")
    # Optional extras for specific modalities
    contains_hate_speech: bool = Field(default=False, description="Whether the content contains hate speech")
    contains_spam: bool = Field(default=False, description="Whether the content appears to be spam")
    contains_misinformation: bool = Field(default=False, description="Whether the content contains misinformation")
    is_disturbing: bool = Field(default=False, description="Whether the content is disturbing")
    is_low_quality: bool = Field(default=False, description="Whether the content is low quality")
    transcription: str = Field(default="", description="Transcription of audio content (audio moderation only)")
