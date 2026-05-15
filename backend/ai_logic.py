def calculate_emission(fuel_rate):
    return round(fuel_rate * 2.31, 2)


def classify_behavior(speed, rpm):
    if speed > 80 and rpm > 3000:
        return "Aggressive"

    elif speed < 40 and rpm < 2000:
        return "Eco"

    return "Normal"


def eco_score(emission):
    return max(0, round(100 - emission * 8))


def suggestion(behavior):
    if behavior == "Aggressive":
        return "Reduce RPM and avoid sudden acceleration"

    elif behavior == "Eco":
        return "Efficient driving detected"

    return "Maintain smoother driving habits"


def process_ai(data):
    emission = calculate_emission(data["fuel_rate"])
    behavior = classify_behavior(data["speed"], data["rpm"])
    score = eco_score(emission)

    data.update({
        "emission": emission,
        "behavior": behavior,
        "eco_score": score,
        "suggestion": suggestion(behavior)
    })

    return data