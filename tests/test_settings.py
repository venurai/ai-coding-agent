from src.config.settings import Settings


def test_settings_load_without_api_key():
    settings = Settings(
        _env_file=None,
        openai_model="test-model",
    )

    assert settings.openai_api_key is None
    assert settings.openai_model == "test-model"