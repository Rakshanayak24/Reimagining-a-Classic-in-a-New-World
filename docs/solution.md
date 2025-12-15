# Solution Documentation

## 1. System Overview

This system transforms public-domain narratives into new worlds by preserving
*narrative invariants*—such as themes, character roles, and moral structure—while
mutating *world variables* like setting, governance, and conflict mechanics.

Rather than generating a one-off creative output, the goal is to design a
reproducible narrative transformation pipeline that can be reused across
multiple stories and contexts.

---

## 2. Approach Diagram

User Input
│
▼
Source Parsing
│
▼
Narrative Invariant Extraction
│
▼
World Variable Mapping
│
▼
Structured Prompt Assembly
│
▼
Narrative Generation
│
▼
Final Reimagined Story


This pipeline explicitly separates *what must remain constant* from *what can
change*, making the transformation logic inspectable and repeatable.

---

## 3. End-to-End System Flow

1. **User Input**  
   The user provides a source narrative (e.g., Ramayana) and a target world
   description (e.g., AI-governed cyberpunk future).

2. **Narrative Invariant Extraction**  
   Core invariants such as themes (dharma, exile, loyalty), character roles
   (hero, companion, antagonist), and moral structure are identified.
   These elements form the backbone of the narrative and must persist across
   transformations.

3. **World Variable Mapping**  
   The target world is translated into variables defining governance,
   conflict modality, and power structures. For example, monarchy is replaced
   with algorithmic governance, and physical warfare is replaced with
   systemic or ideological conflict.

4. **Structured Prompt Assembly**  
   Invariants, world variables, and transformation rules are combined into a
   structured prompt that constrains creativity while allowing variation.

5. **Narrative Generation**  
   The system produces a reimagined narrative that preserves the original
   essence while coherently adapting it to the new world.

This separation ensures consistency, extensibility, and reproducibility.

---

## 4. Why This Design

Pure prompt-based generation is brittle: small prompt changes often lead to
large, unpredictable narrative shifts. By explicitly modeling narrative
invariants and world variables, the system achieves:

- **Coherence** through preserved moral and role structure
- **Reproducibility** through deterministic transformation logic
- **Reusability** across different stories and settings

This approach mirrors real-world AI system design, where constraints are as
important as generative capability.

---

## 5. Alternatives Considered

- **Fully prompt-based approach**  
  Rejected due to lack of control and difficulty in maintaining narrative
  consistency across runs.

- **Few-shot prompting**  
  Considered, but examples often bias outputs and reduce generalizability.

- **Fine-tuned or trained models**  
  Deemed unnecessary for a working demo and outside the scope of this
  assignment.

- **Knowledge graph-based modeling**  
  Promising for future work, but adds complexity beyond the intended scope.

---

## 6. Challenges & Mitigations

- **Coherence drift**  
  Mitigated by locking character roles and thematic invariants.

- **Over-creativity**  
  Controlled through explicit transformation rules and bounded prompts.

- **Cultural misrepresentation or bias**  
  Avoided by abstracting power structures and focusing on ethical dynamics
  rather than stereotypes.

- **Reproducibility**  
  Ensured by avoiding external API calls and keeping the system deterministic.

---

## 7. Future Improvements

- Interactive UI for story remixing
- REST API for batch narrative transformations
- Vector database for mythological motifs and narrative patterns
- Multi-language narrative generation aligned with Pratilipi’s platform
- Optional LLM integration for full story generation

---

## 8. One Clever Idea

Treating *Dharma* as a system-level constraint rather than a moral monologue
reframes an ancient concept as an AI alignment problem, directly connecting
narrative design with modern AI ethics.

# For the demo, narrative invariants are intentionally abstracted to demonstrate the transformation pipeline. Source-specific extraction can be added via extended metadata or retrieval layers.
