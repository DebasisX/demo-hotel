from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from datetime import datetime, timedelta
from bson import ObjectId
import os
from dotenv import load_dotenv
import bcrypt

load_dotenv()

app = Flask(__name__)
CORS(app)

# MongoDB connection
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
DB_NAME = os.getenv('DB_NAME', 'hotel_booking')
client = MongoClient(MONGO_URI)
db = client[DB_NAME]

# Collections
rooms_collection = db.rooms
bookings_collection = db.bookings
reviews_collection = db.reviews
contacts_collection = db.contacts

# Helper function to convert ObjectId to string
def serialize_doc(doc):
    if doc and '_id' in doc:
        doc['_id'] = str(doc['_id'])
    return doc

# Initialize sample rooms if collection is empty
def init_sample_rooms():
    if rooms_collection.count_documents({}) == 0:
        sample_rooms = [
            {
                'name': 'Deluxe Suite',
                'description': 'Spacious suite with city view, king-size bed, and modern amenities.',
                'price': 150,
                'capacity': 2,
                'amenities': ['Wi-Fi', 'TV', 'Mini Bar', 'Air Conditioning', 'Room Service'],
                'images': ['https://images.unsplash.com/photo-1631049307264-da0ec9d70304?w=800', 'https://images.unsplash.com/photo-1611892440504-42a792e24d32?w=800'],
                'available': True
            },
            {
                'name': 'Executive Room',
                'description': 'Comfortable room with queen-size bed, work desk, and premium amenities.',
                'price': 120,
                'capacity': 2,
                'amenities': ['Wi-Fi', 'TV', 'Work Desk', 'Air Conditioning', 'Coffee Maker'],
                'images': ['https://images.unsplash.com/photo-1590490360182-c33d57733427?w=800', 'https://images.unsplash.com/photo-1566665797739-1674de7a421a?w=800'],
                'available': True
            },
            {
                'name': 'Family Room',
                'description': 'Large family room with multiple beds, perfect for families with children.',
                'price': 200,
                'capacity': 4,
                'amenities': ['Wi-Fi', 'TV', 'Extra Beds', 'Air Conditioning', 'Kitchenette', 'Play Area'],
                'images': ['https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?w=800', 'https://images.unsplash.com/photo-1564501049412-61c2a3083791?w=800'],
                'available': True
            },
            {
                'name': 'Presidential Suite',
                'description': 'Luxurious suite with panoramic views, premium furnishings, and exclusive services.',
                'price': 350,
                'capacity': 4,
                'amenities': ['Wi-Fi', 'TV', 'Jacuzzi', 'Mini Bar', 'Butler Service', 'Private Balcony', 'Premium Bedding'],
                'images': ['https://images.unsplash.com/photo-1596394516093-501ba68a0ba6?w=800', 'https://images.unsplash.com/photo-1578683010236-d716f9a3f461?w=800'],
                'available': True
            },
            {
                'name': 'Standard Room',
                'description': 'Cozy room with all essential amenities for a comfortable stay.',
                'price': 80,
                'capacity': 2,
                'amenities': ['Wi-Fi', 'TV', 'Air Conditioning', 'Private Bathroom'],
                'images': ['https://images.unsplash.com/photo-1522771739844-6a9f6d5f14af?w=800', 'https://images.unsplash.com/photo-1566073771259-6a8506099945?w=800'],
                'available': True
            },
            {
                'name': 'Ocean View Room',
                'description': 'Beautiful room with stunning ocean views and balcony access.',
                'price': 180,
                'capacity': 2,
                'amenities': ['Wi-Fi', 'TV', 'Balcony', 'Ocean View', 'Air Conditioning', 'Mini Bar'],
                'images': ['https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?w=800', 'https://images.unsplash.com/photo-1551632436-cbf8dd35adfa?w=800'],
                'available': True
            }
        ]
        rooms_collection.insert_many(sample_rooms)

# Initialize sample reviews
def init_sample_reviews():
    if reviews_collection.count_documents({}) == 0:
        sample_reviews = [
            {
                'name': 'John Smith',
                'rating': 5,
                'comment': 'Excellent service and beautiful rooms. Highly recommended!',
                'date': datetime.now() - timedelta(days=5)
            },
            {
                'name': 'Sarah Johnson',
                'rating': 4,
                'comment': 'Great location and comfortable stay. Staff was very helpful.',
                'date': datetime.now() - timedelta(days=10)
            },
            {
                'name': 'Michael Brown',
                'rating': 5,
                'comment': 'Amazing experience! The presidential suite was beyond expectations.',
                'date': datetime.now() - timedelta(days=15)
            },
            {
                'name': 'Emily Davis',
                'rating': 4,
                'comment': 'Clean rooms and friendly staff. Will definitely come back.',
                'date': datetime.now() - timedelta(days=20)
            }
        ]
        reviews_collection.insert_many(sample_reviews)

# Routes

@app.route('/api/rooms', methods=['GET'])
def get_rooms():
    """Get all available rooms"""
    rooms = list(rooms_collection.find({'available': True}))
    return jsonify([serialize_doc(room) for room in rooms])

@app.route('/api/rooms/<room_id>', methods=['GET'])
def get_room(room_id):
    """Get a specific room by ID"""
    try:
        room = rooms_collection.find_one({'_id': ObjectId(room_id)})
        if room:
            return jsonify(serialize_doc(room))
        return jsonify({'error': 'Room not found'}), 404
    except:
        return jsonify({'error': 'Invalid room ID'}), 400

@app.route('/api/bookings', methods=['POST'])
def create_booking():
    """Create a new booking"""
    data = request.json
    
    try:
        # Validate required fields
        required_fields = ['roomId', 'checkIn', 'checkOut', 'adults', 'children', 'guestName', 'guestEmail', 'guestPhone']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Check if room exists
        room = rooms_collection.find_one({'_id': ObjectId(data['roomId'])})
        if not room:
            return jsonify({'error': 'Room not found'}), 404
        
        # Check if room is available
        if not room.get('available', False):
            return jsonify({'error': 'Room is not available'}), 400
        
        # Check capacity
        total_guests = data['adults'] + data['children']
        if total_guests > room['capacity']:
            return jsonify({'error': f'Room capacity is {room["capacity"]} guests'}), 400
        
        # Parse dates
        check_in = datetime.strptime(data['checkIn'], '%Y-%m-%d')
        check_out = datetime.strptime(data['checkOut'], '%Y-%m-%d')
        
        if check_out <= check_in:
            return jsonify({'error': 'Check-out date must be after check-in date'}), 400
        
        # Check for conflicting bookings
        existing_booking = bookings_collection.find_one({
            'roomId': data['roomId'],
            'status': {'$in': ['confirmed', 'pending']},
            '$or': [
                {
                    'checkIn': {'$lte': check_in},
                    'checkOut': {'$gt': check_in}
                },
                {
                    'checkIn': {'$lt': check_out},
                    'checkOut': {'$gte': check_out}
                },
                {
                    'checkIn': {'$gte': check_in},
                    'checkOut': {'$lte': check_out}
                }
            ]
        })
        
        if existing_booking:
            return jsonify({'error': 'Room is already booked for these dates'}), 400
        
        # Calculate total price
        nights = (check_out - check_in).days
        total_price = room['price'] * nights
        
        # Create booking
        booking = {
            'roomId': data['roomId'],
            'roomName': room['name'],
            'checkIn': check_in,
            'checkOut': check_out,
            'adults': data['adults'],
            'children': data['children'],
            'guestName': data['guestName'],
            'guestEmail': data['guestEmail'],
            'guestPhone': data['guestPhone'],
            'totalPrice': total_price,
            'status': 'confirmed',
            'createdAt': datetime.now()
        }
        
        result = bookings_collection.insert_one(booking)
        booking['_id'] = str(result.inserted_id)
        
        return jsonify(serialize_doc(booking)), 201
        
    except ValueError as e:
        return jsonify({'error': f'Invalid date format: {str(e)}'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/bookings/<booking_id>', methods=['GET'])
def get_booking(booking_id):
    """Get a specific booking by ID"""
    try:
        booking = bookings_collection.find_one({'_id': ObjectId(booking_id)})
        if booking:
            # Convert dates to strings
            booking['checkIn'] = booking['checkIn'].strftime('%Y-%m-%d')
            booking['checkOut'] = booking['checkOut'].strftime('%Y-%m-%d')
            booking['createdAt'] = booking['createdAt'].strftime('%Y-%m-%d %H:%M:%S')
            return jsonify(serialize_doc(booking))
        return jsonify({'error': 'Booking not found'}), 404
    except:
        return jsonify({'error': 'Invalid booking ID'}), 400

@app.route('/api/reviews', methods=['GET'])
def get_reviews():
    """Get all reviews"""
    reviews = list(reviews_collection.find().sort('date', -1))
    for review in reviews:
        if isinstance(review.get('date'), datetime):
            review['date'] = review['date'].strftime('%Y-%m-%d')
    return jsonify([serialize_doc(review) for review in reviews])

@app.route('/api/reviews', methods=['POST'])
def create_review():
    """Create a new review"""
    data = request.json
    
    required_fields = ['name', 'rating', 'comment']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'Missing required field: {field}'}), 400
    
    if not (1 <= data['rating'] <= 5):
        return jsonify({'error': 'Rating must be between 1 and 5'}), 400
    
    review = {
        'name': data['name'],
        'rating': data['rating'],
        'comment': data['comment'],
        'date': datetime.now()
    }
    
    result = reviews_collection.insert_one(review)
    review['_id'] = str(result.inserted_id)
    review['date'] = review['date'].strftime('%Y-%m-%d')
    
    return jsonify(serialize_doc(review)), 201

@app.route('/api/contact', methods=['POST'])
def create_contact():
    """Handle contact form submission"""
    data = request.json
    
    required_fields = ['name', 'email', 'message']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'Missing required field: {field}'}), 400
    
    contact = {
        'name': data['name'],
        'email': data['email'],
        'phone': data.get('phone', ''),
        'message': data['message'],
        'createdAt': datetime.now()
    }
    
    result = contacts_collection.insert_one(contact)
    contact['_id'] = str(result.inserted_id)
    
    return jsonify({'message': 'Thank you for your message. We will get back to you soon!', 'id': contact['_id']}), 201

@app.route('/api/check-availability', methods=['POST'])
def check_availability():
    """Check room availability for given dates"""
    data = request.json
    
    if 'checkIn' not in data or 'checkOut' not in data:
        return jsonify({'error': 'Missing checkIn or checkOut dates'}), 400
    
    try:
        check_in = datetime.strptime(data['checkIn'], '%Y-%m-%d')
        check_out = datetime.strptime(data['checkOut'], '%Y-%m-%d')
        
        if check_out <= check_in:
            return jsonify({'error': 'Check-out date must be after check-in date'}), 400
        
        # Get all rooms
        all_rooms = list(rooms_collection.find({'available': True}))
        available_rooms = []
        
        for room in all_rooms:
            # Check for conflicting bookings
            conflicting_booking = bookings_collection.find_one({
                'roomId': str(room['_id']),
                'status': {'$in': ['confirmed', 'pending']},
                '$or': [
                    {
                        'checkIn': {'$lte': check_in},
                        'checkOut': {'$gt': check_in}
                    },
                    {
                        'checkIn': {'$lt': check_out},
                        'checkOut': {'$gte': check_out}
                    },
                    {
                        'checkIn': {'$gte': check_in},
                        'checkOut': {'$lte': check_out}
                    }
                ]
            })
            
            if not conflicting_booking:
                available_rooms.append(serialize_doc(room))
        
        return jsonify(available_rooms)
        
    except ValueError:
        return jsonify({'error': 'Invalid date format. Use YYYY-MM-DD'}), 400

if __name__ == '__main__':
    init_sample_rooms()
    init_sample_reviews()
    app.run(debug=True, port=5000)

