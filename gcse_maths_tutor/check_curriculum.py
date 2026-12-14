
import json
from pathlib import Path

CURRICULUM_FILE = Path(__file__).parent / "curriculum.json"

EXPECTED_TOPICS = {"N", "A", "R", "G", "P", "S"}

try:
    with open(CURRICULUM_FILE, "r", encoding="utf-8") as file:
        curriculum = json.load(file)

    print("\nAXIOM CURRICULUM CHECK")
    print("=" * 35)

    errors = []
    warnings = []

    # Check course information
    if curriculum.get("course", {}).get("specification_code") != "8300":
        errors.append("Incorrect or missing AQA specification code.")

    topics = curriculum.get("topics", [])

    # Check subject areas
    topic_ids = [topic.get("id") for topic in topics]

    for topic_id in EXPECTED_TOPICS:
        if topic_id not in topic_ids:
            errors.append(f"Missing subject area: {topic_id}")

    if len(topic_ids) != len(set(topic_ids)):
        errors.append("Duplicate subject area IDs found.")

    # Check objectives and sections
    objective_ids = []
    total_objectives = 0

    required_fields = [
        "id",
        "title",
        "basic_foundation",
        "additional_foundation",
        "higher_only",
        "notes",
        "status"
    ]

    for topic in topics:
        print(f"\n{topic.get('name', 'Unnamed topic')}")

        section_ids = [
            section.get("id")
            for section in topic.get("sections", [])
        ]

        if len(section_ids) != len(set(section_ids)):
            errors.append(
                f"Duplicate section IDs in {topic.get('name')}."
            )

        for section in topic.get("sections", []):
            objectives = section.get("objectives", [])

            if not objectives:
                warnings.append(
                    f"Empty section: {section.get('name')}"
                )

            for objective in objectives:
                total_objectives += 1
                objective_id = objective.get("id")

                if objective_id in objective_ids:
                    errors.append(
                        f"Duplicate objective ID: {objective_id}"
                    )

                objective_ids.append(objective_id)

                # Check required fields
                for field in required_fields:
                    if field not in objective:
                        errors.append(
                            f"{objective_id}: Missing field '{field}'"
                        )

                # Check content lists
                content_fields = [
                    "basic_foundation",
                    "additional_foundation",
                    "higher_only"
                ]

                has_content = False

                for field in content_fields:
                    if field in objective:
                        if not isinstance(objective[field], list):
                            errors.append(
                                f"{objective_id}: {field} must be a list."
                            )
                        elif objective[field]:
                            has_content = True

                if not has_content:
                    warnings.append(
                        f"{objective_id}: No learning content entered."
                    )

        print(
            f"  Sections: {len(topic.get('sections', []))}"
        )

    print("\n" + "=" * 35)
    print(f"Total subject areas: {len(topics)}")
    print(f"Total objectives: {total_objectives}")

    print("\nERRORS:", len(errors))

    for error in errors:
        print("ERROR:", error)

    print("\nWARNINGS:", len(warnings))

    for warning in warnings:
        print("WARNING:", warning)

    if not errors:
        print("\nSTRUCTURE CHECK PASSED!")
    else:
        print("\nSTRUCTURE CHECK FAILED.")

except json.JSONDecodeError as error:
    print("JSON ERROR:", error.msg)
    print("Line:", error.lineno)
    print("Column:", error.colno)

except Exception as error:
    print("UNEXPECTED ERROR:", error)
