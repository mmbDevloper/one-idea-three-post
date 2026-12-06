import pytest
from validator import validate_posts, OutputValidationError, parse_and_validate

def valid_posts():
    return {
        "linkedin": "A useful LinkedIn post.",
        "x": "Short post.",
        "instagram": "A caption with value. #Learning",
    }

def test_valid_posts_pass():
    validate_posts(valid_posts())

def test_x_at_280_characters_fails():
    posts = valid_posts()
    posts["x"] = "x" * 280
    with pytest.raises(OutputValidationError):
        validate_posts(posts)

def test_missing_field_fails():
    posts = valid_posts()
    del posts["instagram"]
    with pytest.raises(OutputValidationError):
        validate_posts(posts)

def test_invalid_json_fails():
    with pytest.raises(OutputValidationError):
        parse_and_validate("{not json}")
