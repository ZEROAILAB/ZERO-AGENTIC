import pytest

from zero_agentic.meter import UsageMeter


def test_unknown_provider_usage_remains_unknown():
    assert UsageMeter().to_dict()["cost_usd"] is None


def test_negative_token_usage_rejected():
    with pytest.raises(ValueError):
        UsageMeter(input_tokens=-1).validate()
