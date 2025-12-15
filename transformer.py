
from prompts import SYSTEM_PROMPT, STORY_PROMPT
import json

class StoryTransformer:
    def __init__(self):
        with open("data/story_metadata.json") as f:
            self.metadata = json.load(f)

    def extract_invariants(self, source):
        return self.metadata[source]["invariants"]

    def transform(self, source, world):
        invariants = self.extract_invariants(source)
        essence = self.metadata[source]["essence"]

        prompt = STORY_PROMPT.format(
            essence=essence,
            world=world,
            invariants=invariants
        )

        # In real usage, this prompt is sent to an LLM
        return prompt
