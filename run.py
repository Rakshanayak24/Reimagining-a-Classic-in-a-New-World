# Note: The system outputs the final structured prompt to keep the demo deterministic
# and independent of external LLM APIs.

import json
from prompts import (
    extract_narrative_invariants,
    map_world_variables,
    generate_story_prompt
)

def run_pipeline(source_story, target_world):
    invariants = extract_narrative_invariants(source_story)
    world = map_world_variables(target_world)
    prompt = generate_story_prompt(invariants, world)
    return prompt

if __name__ == "__main__":
    source = input("Source material: ")
    world = input("Target world: ")
    output = run_pipeline(source, world)
    print("\n--- GENERATED PROMPT ---\n")
    print(output)
