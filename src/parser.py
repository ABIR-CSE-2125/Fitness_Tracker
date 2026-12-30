import re

def parse_cardio_set(text: str) -> dict:
    res = {}

    for token in text.split():
        if m := re.fullmatch(r"T(\d+)([ms])", token):
            key = "duration_sec"
            value = int(m.group(1)) * (60 if m.group(2) == "m" else 1)
        elif m := re.fullmatch(r"D(\d+(?:\.\d+)?)km", token, re.IGNORECASE):
            key, value = "distance_km", float(m.group(1))
        elif m := re.fullmatch(r"LV(\d+(?:\.\d+)?)", token, re.IGNORECASE):
            key, value = "level", float(m.group(1))
        else:
            raise ValueError(f"Unknown token: {token!r}")

        if key in res:
            raise ValueError(f"Repeated value: {token!r}")
        res[key] = value

    if "duration_sec" not in res:
        raise ValueError(f"Missing duration: {text!r}")

    return res

def parse_bodyweight_set(text:str) -> dict:
    res = {}
    for token in text.split():
        if m := re.fullmatch(r"x(\d+)",token,re.IGNORECASE):
            key = "reps"
            value = int(m.group(1))
        elif m:= re.fullmatch(r"([+-]\d+(?:\.\d+)?)",token):
            key = "load_kg"
            print(m.group)
            value = float(m.group(1))
        else:
            raise ValueError(f"Unknown token: {token!r}")
        
        if key in res:
                raise ValueError(f"Repeated value: {token!r}")
        res[key] = value

    if "reps" not in res:
            raise ValueError(f"Missing Reps: {text!r}")

    return res

def parse_set(text: str, exercise_type: str) -> dict:
    """
    Parses a set description string into a dictionary of parameters based on the exercise type.

    Args:
        text (str): The set description string.
        exercise_type (str): The type of exercise ('cardio' or 'weighted').

    Returns:
        dict: A dictionary containing the parsed parameters.

    Raises:
        ValueError: If the input string is invalid or missing required parameters.
    """
    if exercise_type == "cardio":
        return parse_cardio_set(text)
    # elif exercise_type == "weighted":
    #     return parse_weighted_set(text)
    elif exercise_type == "bodyweight":
        return parse_bodyweight_set(text)   
    else:
        raise ValueError(f"Unknown exercise type: {exercise_type}")

if __name__ == "__main__":
        print(parse_bodyweight_set("+5 x6"))