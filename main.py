#CLI entry point for the one-idea-three-post application. Parses command-line arguments, generates social media drafts, validates them, and saves the results to a JSON file.
import argparse
import json
import logging 
from pathlib import Path

from dotenv import load_dotenv
from config import OUTPUT_DIR #import the OUTPUT_DIR constant from config.py
from generator import generate_posts #import the generate_posts function from generator.py
from validator import validate_posts #import the validate_posts function from validator.py

def build_parser():
    parser = argparse.ArgumentParser(
        description="Turn one idea into LinkedIn, X, and Instagram drafts."
    )
    #parsing command-line arguments for idea, tone, and output file path
    parser.add_argument("--idea", required=True, help="The content idea to develop.")
    parser.add_argument("--tone", default="professional and conversational",
                        help="Desired writing tone.")
    parser.add_argument("--output", default=str(OUTPUT_DIR / "generated_posts.json"),
                        help="Where to save the JSON result.")
    return parser

def main():
    load_dotenv()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = build_parser().parse_args()

    posts, provider_used, model_used, attempts = generate_posts(args.idea, args.tone)
    validate_posts(posts)

    #Build the result dictionary with the idea, tone, provider, model, and generated posts
    result = {
        "idea": args.idea,
        "tone": args.tone,
        "provider": provider_used,
        "model": model_used,
        "linkedin": posts["linkedin"],
        "x": posts["x"],
        "instagram": posts["instagram"],
    }

    #Ensure the output directory exists and write the result to the specified JSON file
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")

    #Print the generation results, including provider, model, fallback attempts, output path, and the generated posts for each platform
    print("\nGeneration successful!")
    print(f"Provider: {provider_used} ({model_used})")
    print(f"Fallback attempts: {attempts}")
    print(f"Saved JSON: {output_path.resolve()}")
    print("\n--- LinkedIn ---\n" + posts["linkedin"])
    print("\n--- X ---\n" + posts["x"])
    print(f"\nX character count: {len(posts['x'])}/279")
    print("\n--- Instagram ---\n" + posts["instagram"])

if __name__ == "__main__":
    main()
