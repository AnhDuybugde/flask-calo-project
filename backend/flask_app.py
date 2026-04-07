from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Điểm nổi bật: Định tuyến (Routing) cực kỳ đơn giản
@app.route('/api/estimate-calories', methods=['POST'])
def estimate_calories():
    # Flask lấy dữ liệu thô từ request, bạn phải tự kiểm tra
    data = request.get_json()
    
    if not data or 'food_name' not in data:
        return jsonify({"error": "Thiếu thông tin món ăn"}), 400
        
    food_name = data['food_name']
    ingredients = data.get('ingredients', [])
    
    # Giả lập logic AI tính toán calo
    estimated_calories = len(food_name) * 20 + len(ingredients) * 50
    
    # Phải dùng jsonify để chuyển Dictionary của Python thành JSON
    return jsonify({
        "food": food_name,
        "estimated_calories": estimated_calories,
        "message": "Đã xử lý xong (Đồng bộ)"
    })

if __name__ == '__main__':
    print("Khởi động Flask Server tại http://127.0.0.1:5000")
    app.run(port=5000, debug=True)

#python flask_app.py