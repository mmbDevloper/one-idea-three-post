#validate the generated output to ensure it meets the required format and constraints for the one-idea-three-post application.
import json

REQUIRED_FIELDS = {"linkedin", "x", "instagram"}

#class to handle validation errors when the generated content does not meet the required format and constraints.
class OutputValidationError(ValueError):
    """Raised when generated content does not meet the the required format and constraints."""

#function to parse the raw text output from the model and validate it against the required fields and constraints.
def parse_and_validate(raw_text: str) -> dict:
    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise OutputValidationError(f"Model did not return valid JSON: {exc}") from exc
    validate_posts(data)
    return data

#function to validate the parsed output, checking for required fields, data types, and specific constraints like character limits and hashtag presence.
def validate_posts(posts: dict) -> None:
    if not isinstance(posts, dict):
        raise OutputValidationError("Output must be a JSON object.")

    #Check that the output contains exactly the required fields and that each field is a non-empty string.
    if set(posts.keys()) != REQUIRED_FIELDS:
        missing = REQUIRED_FIELDS - set(posts.keys())
        extra = set(posts.keys()) - REQUIRED_FIELDS
        raise OutputValidationError(
            f"Output fields mismatch. Missing: {sorted(missing)}; extra: {sorted(extra)}"
        )

    for field in REQUIRED_FIELDS:
        if not isinstance(posts[field], str) or not posts[field].strip():
            raise OutputValidationError(f"'{field}' must be a non-empty string.")

    #validate post length for X (Twitter) and ensure Instagram caption includes at least one hashtag.
    x_length = len(posts["x"])
    if x_length >= 280:
        raise OutputValidationError(
            f"X draft is {x_length} characters; it must be fewer than 280."
        )

    if not any(tag.startswith("#") for tag in posts["instagram"].split()):
        raise OutputValidationError("Instagram caption must include at least one hashtag.")
