"""
Tests for the unified ModerationResult class.

These tests verify that ModerationResult has the correct attributes
with the expected types and is properly defined as a Pydantic model.
"""

import pytest
from pydantic import ValidationError

from multimodal_moderation.types.moderation_result import ModerationResult


class TestModerationResult:
    """Test the unified ModerationResult class"""

    def test_has_all_required_fields(self):
        """Verify ModerationResult has all required fields"""
        result = ModerationResult(
            rationale="Test rationale",
            contains_pii=True,
            is_unfriendly=False,
            is_unprofessional=True,
        )

        assert hasattr(result, "rationale"), "ModerationResult should have 'rationale' field"
        assert hasattr(result, "contains_pii"), "ModerationResult should have 'contains_pii' field"
        assert hasattr(result, "is_unfriendly"), "ModerationResult should have 'is_unfriendly' field"
        assert hasattr(result, "is_unprofessional"), "ModerationResult should have 'is_unprofessional' field"

    def test_field_types(self):
        """Verify all fields have correct types"""
        result = ModerationResult(
            rationale="Test rationale",
            contains_pii=True,
            is_unfriendly=False,
            is_unprofessional=True,
        )

        assert isinstance(result.rationale, str), "rationale should be a string"
        assert isinstance(result.contains_pii, bool), "contains_pii should be a boolean"
        assert isinstance(result.is_unfriendly, bool), "is_unfriendly should be a boolean"
        assert isinstance(result.is_unprofessional, bool), "is_unprofessional should be a boolean"

    def test_required_fields_are_required(self):
        """Verify required fields cannot be omitted"""
        with pytest.raises(ValidationError):
            ModerationResult(rationale="Test")

    def test_rationale_is_required(self):
        """Verify rationale field is required"""
        with pytest.raises(ValidationError, match="rationale"):
            ModerationResult()

    def test_is_pydantic_model(self):
        """Verify ModerationResult is a Pydantic BaseModel"""
        result = ModerationResult(
            rationale="Test",
            contains_pii=False,
            is_unfriendly=False,
            is_unprofessional=False,
        )
        assert hasattr(result, "model_dump"), "ModerationResult should have model_dump method (Pydantic BaseModel)"
        assert hasattr(result, "model_validate"), "ModerationResult should have model_validate method (Pydantic BaseModel)"

    def test_optional_fields_have_defaults(self):
        """Verify optional fields default correctly"""
        result = ModerationResult(
            rationale="Test",
            contains_pii=False,
            is_unfriendly=False,
            is_unprofessional=False,
        )

        assert result.contains_hate_speech is False
        assert result.contains_spam is False
        assert result.contains_misinformation is False
        assert result.is_disturbing is False
        assert result.is_low_quality is False
        assert result.transcription == ""

    def test_optional_fields_can_be_set(self):
        """Verify optional fields can be set"""
        result = ModerationResult(
            rationale="Test",
            contains_pii=False,
            is_unfriendly=False,
            is_unprofessional=False,
            contains_hate_speech=True,
            is_disturbing=True,
            transcription="Hello world",
        )

        assert result.contains_hate_speech is True
        assert result.is_disturbing is True
        assert result.transcription == "Hello world"
