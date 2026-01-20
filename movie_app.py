from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import uuid

app = FastAPI(title="Movie Ticket Booking API")


movies = {
    1: {"name": "Spider-Man", "available_seats": 50},
    2: {"name": "Avengers", "available_seats": 40},
}

bookings = []


class BookingRequest(BaseModel):
    movie_id: int
    user_name: str
    seats: int

class BookingResponse(BaseModel):
    booking_id: str
    movie_name: str
    user_name: str
    seats: int



@app.get("/movies")
def view_movies():
    """View all movies and available seats"""
    return movies

@app.post("/book", response_model=BookingResponse)
def book_ticket(data: BookingRequest):
    """Book movie tickets"""
    if data.movie_id not in movies:
        raise HTTPException(status_code=404, detail="Movie not found")

    movie = movies[data.movie_id]

    if data.seats > movie["available_seats"]:
        raise HTTPException(status_code=400, detail="Not enough seats available")

    # Reduce seats
    movie["available_seats"] -= data.seats

    booking = {
        "booking_id": str(uuid.uuid4()),
        "movie_name": movie["name"],
        "user_name": data.user_name,
        "seats": data.seats
    }

    bookings.append(booking)
    return booking

@app.get("/bookings")
def view_bookings():
    """View all booked tickets"""
    return bookings
