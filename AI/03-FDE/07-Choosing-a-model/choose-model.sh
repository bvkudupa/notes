#!/bin/bash

model_name=deepseek-v4-pro #deepseek-v4-flash

curl -s "$OPENAI_BASE_URL/v1/chat/completions" \
  --oauth2-bearer "$OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "'${model_name}'","messages": [{"role":"user", "content":"Explain in 3 short bullet points why a web server returns 502 when its backend is down."}]}'
