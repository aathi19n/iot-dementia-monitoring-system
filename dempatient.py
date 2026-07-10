import random
import numpy as np
food_database = {
    "chicken": 31, 
    "rice": 2.7,
    "beans": 21,
    "fish": 26,
    "tofu": 8
}
def recognize_food_items():
    food_items = {"chicken": random.randint(50, 150),  
                  "rice": random.randint(50, 150),
                  "beans": random.randint(50, 150)}
    return food_items
def calculate_food_consumed(food_items):
    consumption_percentage = random.uniform(0.3, 0.9)
    
    food_consumed = {}
    food_left_percentage = {}
    for food, initial_amount in food_items.items():
        consumed_amount = initial_amount * consumption_percentage
        remaining_amount = initial_amount - consumed_amount
        remaining_percentage = (remaining_amount / initial_amount) * 100
        
        food_consumed[food] = consumed_amount
        food_left_percentage[food] = remaining_percentage
    
    return food_consumed, food_left_percentage
def calculate_protein_intake(food_consumed):
    total_protein = 0
    protein_details = {}
    
    for food, consumed_amount in food_consumed.items():
        if food in food_database:
            protein_per_100g = food_database[food]
            protein_in_food = (consumed_amount / 100) * protein_per_100g
            total_protein += protein_in_food
            protein_details[food] = protein_in_food
    return total_protein, protein_details
def analyze_hand_movement(sensor_data):
    movements = len(sensor_data)
    if movements >= 3:
        return "Eating Detected"
    else:
        return "No Eating Activity Detected"
def monitor_food_behavior():
    food_items = recognize_food_items()
    print("Recognized food items:", food_items)
    food_consumed, food_left_percentage = calculate_food_consumed(food_items)
    print("Food consumed (grams):", food_consumed)
    print("Remaining food percentage:", {food: f"{percent:.2f}%" for food, percent in food_left_percentage.items()})
    total_protein, protein_details = calculate_protein_intake(food_consumed)
    print("Protein intake (grams):", protein_details)
    print(f"Total Protein Consumed: {total_protein:.2f} grams")
    hand_data = [(random.randint(10, 30), random.randint(20, 40)) for _ in range(5)]
    hand_movement_status = analyze_hand_movement(hand_data)
    print("Hand Movement Analysis:", hand_movement_status)
monitor_food_behavior()
