import json
from datetime import datetime
from pathlib import Path

from leaderboard_app.models import Participant, Submission

DATA_FILE = Path("datafile/scores.json")  # JSON file to be stored in a /datafile/ folder

# A simple import function to load data from json file into the database
def import_participant_data():
    if not DATA_FILE.exists():
        return "JSON file not found."

    try:
        # Open the file in read mode
        with open(DATA_FILE, "r") as file:
            student_results = json.load(file)

    except json.JSONDecodeError as e:
        return f"JSON formatting error: {e}"
    except Exception as e:
        return f"Unexpected error reading file: {e}"

    # A counter to track how many objects gets stored in the database
    imported_count = 0

    # used enumerate to keep track of errors in line numbers
    for line_no, student_result in enumerate(student_results, start=1):
        try:
            name = student_result["name"]
            participant = Participant.objects.create(fullname=name)

            for submission in student_result.get("submissions", []):
                competition_name = submission.get("name")
                submitted_date_str = submission.get("date")
                score = submission.get("score")

                submitted_on = (
                    datetime.strptime(submitted_date_str, "%d/%m/%Y").date()
                    if submitted_date_str else None
                )

                Submission.objects.create(
                    participant=participant,
                    competition_name=competition_name,
                    submitted_on=submitted_on,
                    score=score
                )

            imported_count += 1

        # Skips records instead of crashing
        # general exception for now, can be expanded to catch more exceptions in the future
        except Exception as e:
            print(f"Skipping entry #{line_no}: unexpected error - {e}")

    return f"Imported {imported_count} new participants."
