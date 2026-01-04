# Luxury Hotel Booking Website

A full-stack hotel booking application built with React, Tailwind CSS, Flask, and MongoDB. This professional website allows users to browse rooms, view details, make bookings with adult/child selection, and manage their reservations.

## Features

- 🏨 **Room Browsing**: View all available rooms with images, descriptions, and amenities
- 🔍 **Room Details**: Detailed view of each room with multiple images
- 📅 **Availability Check**: Check room availability for specific dates
- 📝 **Booking System**: Book rooms with adult/child guest selection
- ✅ **Booking Confirmation**: Receive confirmation with booking details
- 📧 **Contact Form**: Submit inquiries and contact requests
- ⭐ **Reviews**: View and submit guest reviews
- 📍 **Location**: Hotel location and directions
- 🖼️ **Gallery**: Visual gallery of hotel rooms and facilities

## Tech Stack

### Frontend
- **React 18** - UI library
- **React Router** - Navigation
- **Tailwind CSS** - Styling
- **Axios** - HTTP client

### Backend
- **Flask** - Python web framework
- **MongoDB** - Database
- **Flask-CORS** - Cross-origin resource sharing
- **PyMongo** - MongoDB driver

## Prerequisites

Before you begin, ensure you have the following installed:
- **Node.js** (v14 or higher) and npm
- **Python** (v3.8 or higher) and pip
- **MongoDB** (local installation or MongoDB Atlas account)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd b2s
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment (recommended):

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Set up environment variables:

```bash
# Copy the example .env file
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

Edit `.env` file with your MongoDB connection string:

```
MONGO_URI=mongodb://localhost:27017/
DB_NAME=hotel_booking
```

If using MongoDB Atlas, use your connection string:
```
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/
DB_NAME=hotel_booking
```

### 3. Frontend Setup

Navigate to the frontend directory:

```bash
cd ../frontend
```

Install dependencies:

```bash
npm install
```

Create a `.env` file in the frontend directory (optional, defaults to localhost:5000):

```
REACT_APP_API_URL=http://localhost:5000/api
```

## Running the Application

### Start MongoDB

Make sure MongoDB is running on your system:

```bash
# If MongoDB is installed locally, start the service
# Windows (run as administrator)
net start MongoDB

# macOS (if installed via Homebrew)
brew services start mongodb-community

# Linux
sudo systemctl start mongod
```

Or use MongoDB Atlas (cloud) - no local installation needed.

### Start the Backend Server

In the backend directory:

```bash
# Make sure virtual environment is activated
python app.py
```

The Flask server will start on `http://localhost:5000`

### Start the Frontend Development Server

In a new terminal, navigate to the frontend directory:

```bash
cd frontend
npm start
```

The React app will start on `http://localhost:3000` and automatically open in your browser.

## Usage

### For Users

1. **Browse Rooms**: Navigate to the "Rooms" page to see all available rooms
2. **Check Availability**: Use the date filter to check room availability
3. **View Details**: Click on any room to see detailed information and images
4. **Book a Room**: 
   - Select check-in and check-out dates
   - Choose number of adults and children
   - Fill in guest information
   - Confirm booking
5. **View Confirmation**: After booking, you'll receive a confirmation page with booking details
6. **Contact**: Use the contact form to send inquiries
7. **Reviews**: Read and write reviews about your stay

### API Endpoints

#### Get All Rooms
```
GET http://localhost:5000/api/rooms
```

#### Get Room by ID
```
GET http://localhost:5000/api/rooms/{roomId}
```

#### Create Booking
```
POST http://localhost:5000/api/bookings
Body: {
  "roomId": "room_id",
  "checkIn": "2024-01-15",
  "checkOut": "2024-01-20",
  "adults": 2,
  "children": 1,
  "guestName": "John Doe",
  "guestEmail": "john@example.com",
  "guestPhone": "+1234567890"
}
```

#### Check Availability
```
POST http://localhost:5000/api/check-availability
Body: {
  "checkIn": "2024-01-15",
  "checkOut": "2024-01-20"
}
```

#### Get Reviews
```
GET http://localhost:5000/api/reviews
```

#### Submit Contact
```
POST http://localhost:5000/api/contact
Body: {
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "+1234567890",
  "message": "Your message here"
}
```

## Project Structure

```
b2s/
├── backend/
│   ├── app.py              # Flask application
│   ├── requirements.txt    # Python dependencies
│   └── .env.example        # Environment variables example
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/    # Reusable components
│   │   │   ├── Navbar.js
│   │   │   └── Footer.js
│   │   ├── pages/         # Page components
│   │   │   ├── Home.js
│   │   │   ├── Rooms.js
│   │   │   ├── RoomDetails.js
│   │   │   ├── Booking.js
│   │   │   ├── BookingConfirmation.js
│   │   │   ├── Contact.js
│   │   │   ├── Location.js
│   │   │   ├── Reviews.js
│   │   │   └── Gallery.js
│   │   ├── services/
│   │   │   └── api.js     # API service functions
│   │   ├── App.js
│   │   ├── index.js
│   │   └── index.css
│   ├── package.json
│   ├── tailwind.config.js
│   └── postcss.config.js
└── README.md
```

## Database Schema

### Rooms Collection
```javascript
{
  _id: ObjectId,
  name: String,
  description: String,
  price: Number,
  capacity: Number,
  amenities: [String],
  images: [String],
  available: Boolean
}
```

### Bookings Collection
```javascript
{
  _id: ObjectId,
  roomId: String,
  roomName: String,
  checkIn: Date,
  checkOut: Date,
  adults: Number,
  children: Number,
  guestName: String,
  guestEmail: String,
  guestPhone: String,
  totalPrice: Number,
  status: String,
  createdAt: Date
}
```

### Reviews Collection
```javascript
{
  _id: ObjectId,
  name: String,
  rating: Number (1-5),
  comment: String,
  date: Date
}
```

### Contacts Collection
```javascript
{
  _id: ObjectId,
  name: String,
  email: String,
  phone: String,
  message: String,
  createdAt: Date
}
```

## Customization

### Adding New Rooms

Rooms are automatically initialized when the backend starts. To add custom rooms, modify the `init_sample_rooms()` function in `backend/app.py` or add them directly to MongoDB.

### Styling

The project uses Tailwind CSS. Customize colors and styles in `frontend/tailwind.config.js`.

### API Configuration

Update the API base URL in `frontend/src/services/api.js` or set the `REACT_APP_API_URL` environment variable.

## Troubleshooting

### MongoDB Connection Issues
- Ensure MongoDB is running
- Check your connection string in `.env`
- Verify network access if using MongoDB Atlas

### Port Already in Use
- Backend: Change port in `app.py` (default: 5000)
- Frontend: React will prompt to use a different port

### CORS Errors
- Ensure Flask-CORS is installed
- Check that the backend is running
- Verify API URL in frontend configuration

## Production Deployment

### Backend
1. Set `debug=False` in Flask app
- Use a production WSGI server (e.g., Gunicorn)
- Set up proper environment variables
- Use MongoDB Atlas for cloud database

### Frontend
1. Build the production bundle:
   ```bash
   npm run build
   ```
2. Serve the `build` folder using a web server (Nginx, Apache, etc.)
3. Configure API URL for production

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, please open an issue in the repository or contact the development team.

#   d e m o - h o t e l 
 
 #   d e m o - h o t e l 
 
 #   d e m o - h o t e l 
 
 
