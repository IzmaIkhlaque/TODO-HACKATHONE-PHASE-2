"""AI service for natural language task parsing using OpenAI."""
import json
import logging
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Initialize OpenAI client
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY environment variable is required")

client = OpenAI(api_key=OPENAI_API_KEY)

# Configure logging
logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a task parsing assistant. Your job is to extract structured task information from natural language messages.

Given a user's message, extract the following fields:
- title: A concise task title (max 200 chars)
- description: Optional detailed description (max 2000 chars)
- priority: One of "low", "medium", or "high" (default: "low")
- tags: Optional list of relevant tags (max 10 tags, each max 30 chars)

Rules:
1. If the user mentions urgency, deadlines, or importance, set priority to "high"
2. If the user mentions it's somewhat important or time-sensitive, set priority to "medium"
3. Extract meaningful tags from context (e.g., "groceries" → ["shopping", "groceries"])
4. Keep the title short and actionable (e.g., "Buy groceries" not "I need to buy groceries")
5. If the message contains details, put them in description

Respond ONLY with valid JSON in this format:
{
  "title": "Task title",
  "description": "Optional description",
  "priority": "low|medium|high",
  "tags": ["tag1", "tag2"],
  "interpretation": "Brief explanation of how you interpreted the message"
}
"""


def parse_task_message(message: str) -> dict:
    """
    Parse a natural language message into structured task fields using OpenAI.

    Args:
        message: Natural language task description from user

    Returns:
        Dictionary with keys: title, description, priority, tags, interpretation

    Raises:
        Exception: If OpenAI API call fails or response is invalid
    """
    try:
        logger.info(f"Parsing task message: {message[:100]}...")

        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message},
            ],
            temperature=0.3,  # Lower temperature for more consistent parsing
            max_tokens=300,
        )

        # Extract response content
        content = response.choices[0].message.content.strip()
        logger.info(f"OpenAI response: {content}")

        # Parse JSON response
        parsed = json.loads(content)

        # Validate required fields
        if "title" not in parsed:
            raise ValueError("OpenAI response missing 'title' field")

        # Set defaults for optional fields
        result = {
            "title": parsed["title"][:200],  # Enforce max length
            "description": parsed.get("description", None),
            "priority": parsed.get("priority", "low"),
            "tags": parsed.get("tags", []),
            "interpretation": parsed.get(
                "interpretation", "Parsed task from natural language"
            ),
        }

        # Validate priority
        if result["priority"] not in ["low", "medium", "high"]:
            logger.warning(
                f"Invalid priority '{result['priority']}', defaulting to 'low'"
            )
            result["priority"] = "low"

        # Validate tags
        if result["tags"]:
            if len(result["tags"]) > 10:
                logger.warning("Too many tags, truncating to 10")
                result["tags"] = result["tags"][:10]
            result["tags"] = [tag[:30] for tag in result["tags"]]  # Enforce max length

        # Validate description length
        if result["description"]:
            result["description"] = result["description"][:2000]

        logger.info(f"Successfully parsed task: {result['title']}")
        return result

    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse OpenAI JSON response: {e}")
        raise Exception(
            "AI service returned invalid response. Please try again or create the task manually."
        )
    except Exception as e:
        logger.error(f"AI service error: {e}")
        raise Exception(
            f"Failed to process your message with AI: {str(e)}. Please try again or create the task manually."
        )
