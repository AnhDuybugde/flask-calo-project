from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

# Load food database
def load_food_database():
    with open('food_database.json', 'r', encoding='utf-8') as f:
        return json.load(f)

food_db = load_food_database()

def normalize_text(text):
    """Normalize Vietnamese text for matching"""
    return text.lower().strip().replace(' ', '').replace('đ', 'd')

def find_food(food_name):
    """Find food in database with fuzzy matching"""
    normalized = normalize_text(food_name)
    
    # Exact match first
    if normalized in food_db['foods']:
        return food_db['foods'][normalized]
    
    # Fuzzy matching
    for key, food in food_db['foods'].items():
        if normalized in key or key in normalized:
            return food
    
    # Partial matching
    for key, food in food_db['foods'].items():
        if any(word in key for word in normalized.split()):
            return food
    
    return None

def calculate_calories(food_name, ingredients):
    """Calculate calories based on food database and ingredients"""
    food = find_food(food_name)
    
    if not food:
        # Fallback to ingredient-based calculation
        total_calories = 0
        for ingredient in ingredients:
            normalized = normalize_text(ingredient)
            if normalized in food_db['ingredients']:
                total_calories += food_db['ingredients'][normalized]
        return total_calories
    
    # Start with base food calories
    total_calories = food['calories_per_serving']
    
    # Add/adjust based on ingredients
    for ingredient in ingredients:
        normalized = normalize_text(ingredient)
        if normalized in food['ingredients_calories']:
            total_calories += food['ingredients_calories'][normalized]
        elif normalized in food_db['ingredients']:
            total_calories += food_db['ingredients'][normalized]
    
    return total_calories

@app.route('/api/foods', methods=['GET'])
def get_foods():
    """Get list of available foods"""
    foods_list = []
    for key, food in food_db['foods'].items():
        foods_list.append({
            'id': key,
            'name': food['name'],
            'calories_per_serving': food['calories_per_serving']
        })
    return jsonify({'foods': foods_list})

@app.route('/api/ingredients', methods=['GET'])
def get_ingredients():
    """Get list of available ingredients"""
    return jsonify({'ingredients': list(food_db['ingredients'].keys())})

@app.route('/api/estimate-calories', methods=['POST'])
def estimate_calories():
    data = request.get_json()
    
    if not data or 'food_name' not in data:
        return jsonify({"error": "Thiếu thông tin món ăn"}), 400
        
    food_name = data['food_name']
    ingredients = data.get('ingredients', [])
    
    # Calculate calories
    estimated_calories = calculate_calories(food_name, ingredients)
    
    # Find matched food for display
    matched_food = find_food(food_name)
    display_name = matched_food['name'] if matched_food else food_name
    
    return jsonify({
        "food": display_name,
        "estimated_calories": estimated_calories,
        "ingredients_used": ingredients,
        "matched_database": matched_food is not None,
        "message": "Đã tính toán calo dựa trên database món ăn Việt Nam"
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "database_loaded": True})

if __name__ == '__main__':
    print("Khởi động Flask Server tại http://127.0.0.1:5000")
    print(f"Database loaded with {len(food_db['foods'])} foods and {len(food_db['ingredients'])} ingredients")
    app.run(port=5000, debug=True)