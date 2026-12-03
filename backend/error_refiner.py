# error_refiner.py

from gemini_service import generate_code, refine_code
from freecad_executor import execute_freecad
import logging

MAX_RETRIES = 5

# APIs that frequently hallucinate or fail

BLACKLIST = [
".toWire(",
"makeGear(",
"FreeCADGui",
"Draft.",
"PartDesign"
]

async def handle_generation(prompt: str) -> dict:
    logging.info(f"Generating code for prompt: {prompt}")

    code = await generate_code(prompt)

    retries = 0
    last_error = ""
    error_history = []

    while retries < MAX_RETRIES:

        logging.info(
            f"Executing FreeCAD (Attempt {retries + 1})"
        )

        # Block unsupported APIs before execution
        if any(api in code for api in BLACKLIST):
            last_error = (
                "Unsupported API detected: "
                + ", ".join(
                    api for api in BLACKLIST
                    if api in code
                )
            )

            logging.warning(last_error)

            error_history.append(last_error)

            code = await refine_code(
                prompt=prompt,
                error=last_error,
                code=code
            )

            retries += 1
            continue

        result = execute_freecad(code)

        if result["success"]:

            logging.info("Generation successful")

            return {
                "success": True,
                "code": code,
                "files": result["files"],
                "retries": retries,
                "error_history": error_history
            }

        last_error = result["error"]

        logging.warning(
            f"Execution failed: {last_error}"
        )

        error_history.append(last_error)

        previous_code = code

        code = await refine_code(
            prompt=prompt,
            error=last_error,
            code=code
        )

        # Detect if Gemini generated same code
        if code.strip() == previous_code.strip():
            logging.warning(
                "Gemini returned identical code."
            )

        retries += 1

    logging.error(
        "Max retries reached. Generation failed."
    )

    return {
        "success": False,
        "error": (
            "Failed after max retries.\n"
            f"Last error: {last_error}"
        ),
        "code": code,
        "error_history": error_history
    }
