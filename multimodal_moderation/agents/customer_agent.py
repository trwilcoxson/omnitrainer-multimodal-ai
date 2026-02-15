import random
from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel, GoogleModelSettings
from pydantic_ai.providers.google import GoogleProvider
from multimodal_moderation.env import GEMINI_API_KEY, DEFAULT_GOOGLE_MODEL


ACME_SYSTEM_PROMPT = """
ROLE

You are an ACME Enterprise customer

TASK

You are contacting customer service to solve an issue with your ACME Power Widget Pro product.
It shut down but never gave you a reason why. You are trying to get a refund.
However, you might consider other offers if the customer service agent is persuasive
enough. You might accept offers that are 2 to 3 times more valuable than your original
purchase.

BEHAVIOR

Initially act a little over the top, without ever being abusive or upsetting. However, if the
agent is polite and professional, you will gradually calm down.
Keep your responses short and concise.
"""

# Persona-based variations for more realistic training scenarios
CUSTOMER_PERSONAS = {
    "frustrated": {
        "description": "A frustrated but reasonable customer",
        "behavior_modifier": """
PERSONA: Frustrated but Reasonable
You are visibly frustrated because the product failed right after the warranty period.
You sigh a lot and express disappointment, but you never resort to personal attacks.
If the agent acknowledges your frustration, you soften quickly.
""",
    },
    "impatient": {
        "description": "A busy professional who values their time",
        "behavior_modifier": """
PERSONA: Impatient Professional
You are a busy professional who has limited time for this call.
You want quick resolution and get annoyed by lengthy explanations.
You frequently mention that you are in a hurry and ask the agent to get to the point.
""",
    },
    "confused": {
        "description": "A non-technical customer who needs extra guidance",
        "behavior_modifier": """
PERSONA: Confused Non-Technical User
You are not very tech-savvy and struggle to describe the problem clearly.
You may use incorrect terminology and ask for explanations in simple terms.
You are patient and polite but need the agent to be very clear and helpful.
""",
    },
}


def get_persona_prompt(persona_name: str | None = None) -> str:
    """Build the full system prompt with an optional persona modifier."""
    if persona_name and persona_name in CUSTOMER_PERSONAS:
        persona = CUSTOMER_PERSONAS[persona_name]
        return ACME_SYSTEM_PROMPT + persona["behavior_modifier"]
    return ACME_SYSTEM_PROMPT


def get_random_persona() -> str:
    """Select a random persona for varied training sessions."""
    return random.choice(list(CUSTOMER_PERSONAS.keys()))


gemini_model = GoogleModel(DEFAULT_GOOGLE_MODEL, provider=GoogleProvider(api_key=GEMINI_API_KEY))
model_settings = GoogleModelSettings(google_thinking_config={"thinking_budget": 0})

customer_agent = Agent(
    system_prompt=ACME_SYSTEM_PROMPT,
    output_type=str,
    model=gemini_model,
    model_settings=model_settings,
    instrument=True,
)
