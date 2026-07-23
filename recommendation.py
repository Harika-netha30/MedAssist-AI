def get_recommendation(disease, risk):

    if risk == "High":

        return (
            "Your symptoms indicate a higher risk level. "
            "Please consider consulting a qualified healthcare "
            "professional for proper evaluation."
        )

    elif risk == "Moderate":

        return (
            "Monitor your symptoms carefully, maintain adequate "
            "hydration and rest, and consider seeking professional "
            "medical advice if symptoms continue or worsen."
        )

    else:

        return (
            "The current assessment indicates a lower risk level. "
            "Continue maintaining healthy habits and monitor your "
            "symptoms."
        )