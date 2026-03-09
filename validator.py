import re
from config import *

def check_banned_words(text):
    violations = []
    for word in BANNED_WORDS:
        if re.search(rf"\b{word}\b", text.lower()):
            violations.append(f"Banned word used: {word}")
    return violations


def check_meta_limits(meta_title, meta_description):
    violations = []

    if len(meta_title) > MAX_META_TITLE:
        violations.append("Meta title too long")

    if len(meta_description) > MAX_META_DESCRIPTION:
        violations.append("Meta description too long")

    return violations


def check_description(desc):
    words = len(desc.split())

    if words < DESC_MIN or words > DESC_MAX:
        return ["Description word count violation"]

    return []


def check_bullets(bullets_html):

    bullets = re.findall(r"<li>(.*?)</li>", bullets_html)

    violations = []

    if len(bullets) != TOTAL_BULLETS:
        violations.append("Incorrect number of bullets")

    for bullet in bullets:
        if len(bullet) > MAX_BULLET_LENGTH:
            violations.append("Bullet exceeds 85 characters")

    return violations


def validate_output(result):

    violations = []

    text_blob = " ".join(result.values())

    violations += check_banned_words(text_blob)

    violations += check_meta_limits(
        result["meta_title"],
        result["meta_description"]
    )

    violations += check_description(result["description"])

    violations += check_bullets(result["bullets_html"])

    return violations