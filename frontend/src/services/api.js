import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const getRooms = () => api.get('/rooms');
export const getRoom = (id) => api.get(`/rooms/${id}`);
export const createBooking = (bookingData) => api.post('/bookings', bookingData);
export const getBooking = (id) => api.get(`/bookings/${id}`);
export const getReviews = () => api.get('/reviews');
export const createReview = (reviewData) => api.post('/reviews', reviewData);
export const submitContact = (contactData) => api.post('/contact', contactData);
export const checkAvailability = (dates) => api.post('/check-availability', dates);

export default api;

