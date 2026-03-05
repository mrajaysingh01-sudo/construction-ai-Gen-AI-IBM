def generate_ai_suggestion(area, floors):

    if area > 1500:
        return "Large project detected. Increase workforce and material buffer."

    if floors >= 3:
        return "Multi-floor construction requires extra safety supervision."

    return "Project size is balanced and execution looks feasible."