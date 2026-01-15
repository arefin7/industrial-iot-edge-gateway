from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str
    env: str

    mqtt_broker: str
    mqtt_port: int = 8883
    mqtt_client_id: str
    mqtt_topic_telemetry: str

    db_url: str
    redis_url: str

    key_vault_uri: str
    device_id: str

    model_config = {
        "env_file": ".env",
        "case_sensitive": False
    }


settings = Settings()
