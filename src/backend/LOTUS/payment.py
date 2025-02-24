#! /usr/bin/env python3.6
"""
stripe.py
Stripe Sample.
Python 3.6 or newer required.
"""
import os
#from flask import Flask, jsonify, redirect, request
from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
import stripe



# This is your test secret API key.
stripe.api_key = 'sk_test_51Qw5QM08yxMUUHDIEPUWXqESddufAj7oQU8jrw7QlYHvDKK3cMYkQZaYtVeJUXjhsMn8nPIHPoWwVQ5pk6P50E2p00hpgg2FQL'

# app = Flask(__name__,
#             static_url_path='',
#             static_folder='public')

YOUR_DOMAIN = 'http://localhost:8000'
PRICE_ID = 'price_1Qw5US08yxMUUHDIQdhEOyeU'
stripe_router = APIRouter(tags=["Stripe"])

@stripe_router.post('/create-checkout-session', status_code=201)
def create_checkout_session():
    try:
        session = stripe.checkout.Session.create(
            ui_mode='embedded',
            line_items=[
                {
                    'price': PRICE_ID,
                    'quantity': 1,
                },
            ],
            mode='payment',
            return_url=YOUR_DOMAIN + '/return?session_id={CHECKOUT_SESSION_ID}',
        )
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)
    
    # Return both session ID and client secret
    return JSONResponse(content={
        "session_id": session.id,  # <-- This is important!
        "clientSecret": session.client_secret
    })

@stripe_router.post("/create-payment-intent", status_code=201)
def create_payment_intent():   
    try:
        payment_intent = stripe.PaymentIntent.create(
            amount=1099,
            currency='usd',
            payment_method_types=['card'],
        )
        client_secret = payment_intent.client_secret;
        return JSONResponse(content={"client_secret": client_secret})
    
    except:
        return JSONResponse(content={"error": str("Failed to create intent")}, status_code=500)
    

# @stripe_router.get('/session-status', status_code=200)
# def session_status(request: Request):
#   session = stripe.checkout.Session.retrieve(request.query_params.get('session_id'))

#   return JSONResponse(content={"status": session.status, "customer_email": session.customer_details.email})

@stripe_router.get('/session-status', status_code=200)
def session_status(session_id: str = None):
    # session_id = request.query_params.get('session_id')
    
    # Validate session_id before proceeding
    if not session_id:
        return JSONResponse(content={"error": "Missing session_id in request"}, status_code=400)
    
    try:
        session = stripe.checkout.Session.retrieve(session_id)
        return JSONResponse(content={
            "status": session.status,
            "customer_email": session.customer_details.email
        })
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)


# if __name__ == '__main__':
#     app.run(port=4242)