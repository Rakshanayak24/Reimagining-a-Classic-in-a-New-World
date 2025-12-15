
def extract_narrative_invariants(source):
    return {
        "themes": ["duty", "exile", "temptation", "ethical power"],
        "roles": {
            "hero": "principled leader",
            "companion": "loyal protector",
            "antagonist": "unchecked power"
        }
    }

def map_world_variables(world):
    return {
        "setting": world,
        "governance": "algorithmic",
        "conflict_mode": "ethical and systemic"
    }

def generate_story_prompt(invariants, world):
    return f"""
You are a narrative transformation engine.

Narrative invariants:
Themes: {invariants['themes']}
Roles: {invariants['roles']}

Target world:
{world}

Rules:
- Preserve moral structure
- Replace physical conflict with systemic conflict
- Ensure character agency

Generate a coherent reimagined narrative.
"""
