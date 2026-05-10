"""Fireworks AI provider profile."""

from providers import register_provider
from providers.base import ProviderProfile

fireworks = ProviderProfile(
    name="fireworks",
    aliases=("fireworks-ai", "fireworksai"),
    display_name="Fireworks AI",
    description="Fireworks AI — OpenAI-compatible inference API",
    signup_url="https://fireworks.ai/",
    env_vars=("FIREWORKS_API_KEY", "FIREWORKS_BASE_URL"),
    base_url="https://api.fireworks.ai/inference/v1",
    auth_type="api_key",
)

register_provider(fireworks)
