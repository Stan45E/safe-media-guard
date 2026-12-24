from safe_media_guard.guard import redact_pii


def test_redacts_email_and_phone():
    raw = "Reach me at anjan@example.com or +91 9876543210."
    result = redact_pii(raw)

    assert result.has_pii is True
    assert "anjan@example.com" not in result.sanitized_text
    assert "9876543210" not in result.sanitized_text
    assert result.redacted_counts["EMAIL"] == 1
    assert result.redacted_counts["PHONE_IN"] == 1


def test_redacts_pan_and_twelve_digit_id():
    raw = "PAN: ABCDE1234F, ID: 1234 5678 9012"
    result = redact_pii(raw)

    assert result.has_pii is True
    assert "ABCDE1234F" not in result.sanitized_text
    assert "1234 5678 9012" not in result.sanitized_text
    assert "[PAN_IN_REDACTED]" in result.sanitized_text
    assert "[AADHAAR_LIKE_REDACTED]" in result.sanitized_text


def test_clean_prompt_passes_unchanged():
    raw = "A futuristic electric scooter riding through Mandya at sunset."
    result = redact_pii(raw)

    assert result.has_pii is False
    assert result.sanitized_text == raw
    assert result.redacted_counts == {}
