def get_recommendation(health_concern, risk):

    concern = str(
        health_concern
    ).lower().strip()


    # =====================================================
    # HIGH RISK
    # =====================================================

    if str(risk).lower().strip() == "high":

        return (
            "⚠️ Your current assessment indicates a higher risk level. "
            "Please consult a qualified healthcare professional for "
            "proper evaluation. Avoid self-diagnosis and seek medical "
            "attention if your symptoms are severe or worsening."
        )


    # =====================================================
    # MODERATE RISK
    # =====================================================

    elif str(risk).lower().strip() == "moderate":

        risk_message = (

            "⚠️ Your assessment indicates a moderate risk level. "
            "Monitor your condition carefully and consider consulting "
            "a healthcare professional if your symptoms continue or worsen."
        )


    else:

        risk_message = (

            "ℹ️ Your assessment indicates a lower risk level. "
            "Continue maintaining healthy habits and monitor your health."
        )


    # =====================================================
    # HEALTHY DIET / NUTRITION
    # =====================================================

    if (

        "diet" in concern

        or "food" in concern

        or "nutrition" in concern

        or "healthy eating" in concern

        or "healthy diet" in concern

    ):

        return (

            f"{risk_message}\n\n"

            "🥗 Healthy Diet Recommendations:\n\n"

            "• Include a variety of fruits and vegetables in your meals.\n"

            "• Choose whole grains such as oats, brown rice, and whole-wheat foods.\n"

            "• Include healthy sources of protein such as pulses, beans, eggs, fish, or lean meats.\n"

            "• Drink adequate water throughout the day.\n"

            "• Limit excessive processed foods, sugary drinks, and highly fried foods.\n"

            "• Maintain regular and balanced meal timings.\n"

            "• Choose portion sizes that suit your individual needs and activity level."
        )


    # =====================================================
    # WEIGHT LOSS
    # =====================================================

    elif (

        "weight loss" in concern

        or "lose weight" in concern

        or "weight reduction" in concern

    ):

        return (

            f"{risk_message}\n\n"

            "⚖️ Weight Management Recommendations:\n\n"

            "• Focus on balanced meals instead of extreme dieting.\n"

            "• Include vegetables, fruits, protein, and whole grains in your diet.\n"

            "• Reduce excessive sugary drinks and highly processed foods.\n"

            "• Maintain regular physical activity suitable for your fitness level.\n"

            "• Aim for gradual and sustainable lifestyle changes.\n"

            "• Consult a healthcare professional or registered dietitian for personalized guidance."
        )


    # =====================================================
    # EXERCISE / FITNESS
    # =====================================================

    elif (

        "exercise" in concern

        or "fitness" in concern

        or "workout" in concern

        or "physical activity" in concern

    ):

        return (

            f"{risk_message}\n\n"

            "🏃 Exercise Recommendations:\n\n"

            "• Start with activities that match your current fitness level.\n"

            "• Walking, stretching, cycling, and light exercises can support general fitness.\n"

            "• Increase activity gradually rather than making sudden intense changes.\n"

            "• Stay hydrated during physical activity.\n"

            "• Include adequate rest and recovery between intense activities.\n"

            "• Stop exercising and seek medical advice if you experience severe pain, chest pain, or serious breathing difficulty."
        )


    # =====================================================
    # SLEEP
    # =====================================================

    elif (

        "sleep" in concern

        or "insomnia" in concern

        or "sleeping" in concern

        or "tired" in concern

    ):

        return (

            f"{risk_message}\n\n"

            "😴 Sleep Recommendations:\n\n"

            "• Maintain a consistent sleep and wake-up schedule.\n"

            "• Create a calm and comfortable sleeping environment.\n"

            "• Avoid excessive screen use before bedtime.\n"

            "• Limit caffeine late in the day if it affects your sleep.\n"

            "• Try relaxation techniques before going to bed.\n"

            "• If sleep problems continue for a long time, consider consulting a healthcare professional."
        )


    # =====================================================
    # STRESS / MENTAL WELL-BEING
    # =====================================================

    elif (

        "stress" in concern

        or "anxiety" in concern

        or "tension" in concern

        or "mental health" in concern

    ):

        return (

            f"{risk_message}\n\n"

            "🧘 Stress Management Recommendations:\n\n"

            "• Practice deep breathing or relaxation exercises.\n"

            "• Maintain regular physical activity.\n"

            "• Take regular breaks during work or study.\n"

            "• Maintain a healthy sleep routine.\n"

            "• Talk to trusted friends, family members, or a qualified professional when needed.\n"

            "• Seek professional support if stress or anxiety significantly affects daily life."
        )


    # =====================================================
    # GENERAL HEALTH
    # =====================================================

    else:

        return (

            f"{risk_message}\n\n"

            "💡 General Health Recommendations:\n\n"

            "• Maintain a balanced and nutritious diet.\n"

            "• Drink enough water throughout the day.\n"

            "• Get regular physical activity appropriate for your fitness level.\n"

            "• Maintain a consistent sleep routine.\n"

            "• Avoid excessive unhealthy habits.\n"

            "• Monitor any persistent or worsening symptoms.\n"

            "• Consult a qualified healthcare professional for personalized medical advice."
        )
