reply = {
    "model": "deepseek-v4-flash",
    "choices": [
        {
            "message": {
                "role": "assistant",
                "content": "Restart the nightly backup job on server db-02.",
            },
            "finish_reason": "stop",
        }
    ],
    "usage": {"prompt_tokens": 180, "completion_tokens": 23},
}
print(reply["choices"][0]["message"]["content"])
print(reply["usage"]["prompt_tokens"] + reply["usage"]["completion_tokens"])