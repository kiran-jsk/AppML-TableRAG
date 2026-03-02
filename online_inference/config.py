import os

# DeepSeek v3 config (original — kept for reference)
v3_config = {
    "url": "YOUR_DEEPSEEK_ENDPOINT",
    "model": "deepseek_chat",
    "api_key": "YOUR_DEEPSEEK_KEY"
}

# OpenAI config — uses OPENAI_API_KEY environment variable
# base_url is left as default (https://api.openai.com/v1)
openai_config = {
    "url": "https://api.openai.com/v1",
    "model": "gpt-4o-mini",  # Use gpt-4o-mini to minimize API costs
    "api_key": os.environ.get("OPENAI_API_KEY", "")
}

# SQL service URL — the offline Flask service (must be running before online inference)
sql_service_url = "http://localhost:5000"

config_mapping = {
    "v3": v3_config,
    "openai": openai_config,
    "gpt-4o": openai_config,
    "gpt-4o-mini": openai_config,
}
