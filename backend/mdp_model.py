def wellness_recommendation(stress, sleep, mood):

    if stress == "high" and sleep == "poor":
        action = "Try breathing exercise and improve sleep routine"
        reward = 10

    elif mood == "low":
        action = "Take a short walk and talk with someone"
        reward = 8

    elif stress == "medium":
        action = "Practice meditation for 10 minutes"
        reward = 7

    else:
        action = "Maintain your healthy routine"
        reward = 5

    return action, reward