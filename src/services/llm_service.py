
import base64
import time

from openai import OpenAI

from src.core.config import (
    DEEPSEEK_API_KEY,
    DEEPSEEK_MODEL,
    validate_config,
)


SUPPORTED_IMAGE_TYPES = {
    "image/jpeg",
    "image/png",
    "image/gif",
    "image/webp",
}



def generate_response(
    history: list,
    system_instruction: str,
    image_bytes: bytes = None,
    image_mime_type: str = None,
) -> str:
    """
    Sends conversation history and optional image input to DeepSeek.
    Automatically retries once if DeepSeek returns an empty response.
    """

    validate_config()

    client = OpenAI(
        api_key=DEEPSEEK_API_KEY,
        base_url="https://api.deepseek.com",
    )

    print(f"[DeepSeek] Using model: {DEEPSEEK_MODEL}", flush=True)

    if image_bytes is not None:
        if image_mime_type not in SUPPORTED_IMAGE_TYPES:
            raise ValueError("Unsupported image format.")

        encoded_image = base64.b64encode(image_bytes).decode("utf-8")

    messages = [
        {"role": "system", "content": system_instruction}
    ]

    for index, message in enumerate(history):
        content = message["content"]

        # Attach the uploaded image to the latest user message.
        if image_bytes is not None and index == len(history) - 1:
            content = [
                {
                    "type": "text",
                    "text": content or "Please analyze this image.",
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": (
                            f"data:{image_mime_type};base64,"
                            f"{encoded_image}"
                        ),
                        "detail": "auto",
                    },
                },
            ]

        messages.append({
            "role": message["role"],
            "content": content,
        })

    answer = None
    finish_reason = None

    # Maximum of two attempts: original request + one retry.
    for attempt in range(1, 3):

        print(
            f"[DeepSeek] Request attempt {attempt}/2",
            flush=True,
        )

        start_time = time.perf_counter()

        response = client.chat.completions.create(
            model=DEEPSEEK_MODEL,
            messages=messages,
            max_tokens=2000,
            temperature=0.7,
        )

        elapsed = time.perf_counter() - start_time

        print(
            f"[DeepSeek] Response received in {elapsed:.3f} seconds",
            flush=True,
        )

        if response.choices:
            choice = response.choices[0]
            answer = choice.message.content
            finish_reason = choice.finish_reason

            print(
                f"[DeepSeek] Finish reason: {finish_reason}",
                flush=True,
            )

            if response.usage:
                print(
                    f"[DeepSeek] Output tokens: "
                    f"{response.usage.completion_tokens}",
                    flush=True,
                )

            if answer and answer.strip():
                break

        print(
            f"[DeepSeek] Empty response on attempt {attempt}.",
            flush=True,
        )

        if attempt == 1:
            print(
                "[DeepSeek] Retrying request once...",
                flush=True,
            )

    # Raise a clear error if both attempts return empty.
    if not answer or not answer.strip():
        raise RuntimeError(
            "DeepSeek returned an empty response after 2 attempts. "
            "Please try again."
        )

    if finish_reason == "length":
        answer += (
            "\n\n⚠️ The response reached the output token limit. "
            "Please ask TechBuddy to continue."
        )

    return answer

