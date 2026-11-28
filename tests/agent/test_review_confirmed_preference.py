"""Both skill-writing review prompts tell the fork that thanks for already-instructed behaviour is
not a new lesson, and that a task-independent preference never goes into a skill.

Without it, "thanks for the pushback" (already in USER.md) was filed as a patch to whichever topic
skill the session had loaded.
"""

from agent.background_review import _COMBINED_REVIEW_PROMPT, _SKILL_REVIEW_PROMPT

_RULE_MARKERS = (
    "already instructed there, the agent was following it: save nothing",
    "does not own a preference just because it was loaded",
)


def test_confirmed_preference_rule_is_in_both_skill_writing_prompts():
    for marker in _RULE_MARKERS:
        assert marker in _SKILL_REVIEW_PROMPT
        assert marker in _COMBINED_REVIEW_PROMPT
