def get_response(user_message):

    message = user_message.lower()

    if "fever" in message:

        return (
            "Fever is a temporary increase in body temperature. "
            "It may occur with infections or other conditions. "
            "Stay hydrated and seek professional medical advice "
            "if the fever is severe or persistent."
        )

    elif "cough" in message:

        return (
            "A cough can occur due to infections, allergies, or "
            "irritation. If the cough is severe, persistent, or "
            "associated with breathing difficulty, consult a "
            "qualified healthcare professional."
        )

    elif "headache" in message:

        return (
            "Headaches can have several causes, including stress, "
            "dehydration, lack of sleep, or other conditions. "
            "If the headache is severe or unusual, seek medical advice."
        )

    elif "dehydration" in message:

        return (
            "Common signs of dehydration may include thirst, dry mouth, "
            "tiredness, dizziness, and reduced urination. Drinking "
            "sufficient fluids can help maintain hydration."
        )

    elif "healthy diet" in message:

        return (
            "A balanced diet generally includes fruits, vegetables, "
            "whole grains, protein sources, and sufficient fluids."
        )

    elif "exercise" in message:

        return (
            "Regular physical activity can support overall health. "
            "Choose activities appropriate for your fitness level "
            "and consult a healthcare professional when necessary."
        )

    elif "hello" in message or "hi" in message:

        return (
            "Hello! 👋 I am MedAssist AI. "
            "You can ask me general health-related questions."
        )

    else:

        return (
            "I can provide general health information about topics "
            "such as fever, cough, headache, dehydration, healthy "
            "diet, and exercise. For personal medical concerns, "
            "please consult a qualified healthcare professional."
        )