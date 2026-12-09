"""Usage meter. Missing provider usage values remain unknown."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class UsageMeter:
    input_tokens: int | None = None
    output_tokens: int | None = None
    cached_input_tokens: int | None = None
    cost_usd: float | None = None
    elapsed_seconds: float | None = None

    def validate(self) -> None:
        for key in ("input_tokens", "output_tokens", "cached_input_tokens"):
            value = getattr(self, key)
            if value is not None and value < 0:
                raise ValueError(f"{key} cannot be negative")
        if self.cost_usd is not None and self.cost_usd < 0:
            raise ValueError("cost_usd cannot be negative")
        if self.elapsed_seconds is not None and self.elapsed_seconds < 0:
            raise ValueError("elapsed_seconds cannot be negative")

    def to_dict(self) -> dict[str, int | float | None]:
        self.validate()
        return {
            "input_tokens": self.input_tokens,
            "output_tokens": self.output_tokens,
            "cached_input_tokens": self.cached_input_tokens,
            "cost_usd": self.cost_usd,
            "elapsed_seconds": self.elapsed_seconds,
        }
