from flask import Blueprint, request, jsonify
from app import db
from app.models.item import Item

items_bp = Blueprint('items', __name__, url_prefix='/api/items')

# CREATE - Add new item
@items_bp.route('', methods=['POST'])
def create_item():
    """Create a new item"""
    data = request.json
    
    if not data or not data.get('name'):
        return jsonify({"error": "Name is required"}), 400
    
    try:
        item = Item(
            name=data.get('name'),
            price=data.get('price'),
            description=data.get('description')
        )
        db.session.add(item)
        db.session.commit()
        return jsonify({"message": "Item added", "data": item.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

# READ - Get all items
@items_bp.route('', methods=['GET'])
def get_items():
    """Get all items with pagination"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    paginated = Item.query.paginate(page=page, per_page=per_page)
    items = [item.to_dict() for item in paginated.items]
    
    return jsonify({
        "data": items,
        "total": paginated.total,
        "pages": paginated.pages,
        "current_page": page
    })

# READ - Get single item by ID
@items_bp.route('/<int:id>', methods=['GET'])
def get_item(id):
    """Get single item by ID"""
    item = Item.query.get(id)
    
    if not item:
        return jsonify({"error": "Item not found"}), 404
    
    return jsonify(item.to_dict())

# UPDATE - Modify item
@items_bp.route('/<int:id>', methods=['PUT'])
def update_item(id):
    """Update an item"""
    item = Item.query.get(id)
    
    if not item:
        return jsonify({"error": "Item not found"}), 404
    
    data = request.json
    if not data:
        return jsonify({"error": "Invalid data"}), 400
    
    try:
        item.name = data.get('name', item.name)
        item.price = data.get('price', item.price)
        item.description = data.get('description', item.description)
        db.session.commit()
        return jsonify({"message": "Item updated", "data": item.to_dict()})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

# DELETE - Remove item
@items_bp.route('/<int:id>', methods=['DELETE'])
def delete_item(id):
    """Delete an item"""
    item = Item.query.get(id)
    
    if not item:
        return jsonify({"error": "Item not found"}), 404
    
    try:
        db.session.delete(item)
        db.session.commit()
        return jsonify({"message": "Item deleted", "data": item.to_dict()})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
