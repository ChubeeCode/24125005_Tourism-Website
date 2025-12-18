from flask import Flask, render_template, request, jsonify, session
import requests
from googletrans import Translator
import firebase_admin
from firebase_admin import credentials, auth
import os
from functools import wraps
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.urandom(24)  # For session management

# OpenWeather API Key (from environment)
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
if not OPENWEATHER_API_KEY:
    print("Warning: OPENWEATHER_API_KEY not found in .env file")

# FastAPI Backend URL (will be updated if ngrok is used)
FASTAPI_BACKEND_URL = "http://localhost:8000"
USE_NGROK = os.getenv("USE_NGROK", "false").lower() == "true"

# Initialize Firebase Admin SDK
# Note: You need to download your Firebase service account key JSON file
# and save it as 'firebase-credentials.json' in the project root
try:
    cred = credentials.Certificate('firebase-credentials.json')
    firebase_admin.initialize_app(cred)
except Exception as e:
    print(f"Warning: Firebase initialization failed: {e}")
    print("Please add your firebase-credentials.json file to enable authentication")

# Initialize translator
translator = Translator()

# Decorator to verify Firebase token
def verify_token(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'No token provided'}), 401
        
        try:
            # Remove 'Bearer ' prefix if present
            if token.startswith('Bearer '):
                token = token.split('Bearer ')[1]
            
            decoded_token = auth.verify_id_token(token)
            request.user = decoded_token
            return f(*args, **kwargs)
        except Exception as e:
            return jsonify({'error': 'Invalid token', 'details': str(e)}), 401
    
    return decorated_function

@app.route('/api/backend-url')
def get_backend_url():
    """Return the FastAPI backend URL (localhost or ngrok)"""
    global FASTAPI_BACKEND_URL
    
    # Try to detect ngrok URL from FastAPI backend
    if USE_NGROK:
        try:
            # Check if ngrok info is available
            ngrok_api_response = requests.get('http://localhost:4040/api/tunnels', timeout=2)
            if ngrok_api_response.ok:
                tunnels = ngrok_api_response.json().get('tunnels', [])
                for tunnel in tunnels:
                    if tunnel.get('proto') == 'https' and '8000' in tunnel.get('config', {}).get('addr', ''):
                        FASTAPI_BACKEND_URL = tunnel['public_url']
                        break
        except:
            pass  # Fallback to localhost if ngrok not available
    
    return jsonify({
        'backend_url': FASTAPI_BACKEND_URL,
        'use_ngrok': USE_NGROK
    })

@app.route('/api/firebase-config')
def get_firebase_config():
    """Return Firebase configuration from environment"""
    return jsonify({
        'apiKey': os.getenv('FIREBASE_API_KEY'),
        'authDomain': os.getenv('FIREBASE_AUTH_DOMAIN'),
        'projectId': os.getenv('FIREBASE_PROJECT_ID'),
        'storageBucket': os.getenv('FIREBASE_STORAGE_BUCKET'),
        'messagingSenderId': os.getenv('FIREBASE_MESSAGING_SENDER_ID'),
        'appId': os.getenv('FIREBASE_APP_ID'),
        'measurementId': os.getenv('FIREBASE_MEASUREMENT_ID')
    })

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/auth/verify', methods=['POST'])
def verify_user_token():
    """Verify Firebase ID token"""
    data = request.json
    token = data.get('idToken')
    
    if not token:
        return jsonify({'error': 'No token provided'}), 400
    
    try:
        decoded_token = auth.verify_id_token(token)
        uid = decoded_token['uid']
        email = decoded_token.get('email')
        
        return jsonify({
            'success': True,
            'uid': uid,
            'email': email,
            'message': 'Token verified successfully'
        })
    except Exception as e:
        return jsonify({'error': 'Invalid token', 'details': str(e)}), 401

@app.route('/api/auth/user', methods=['GET'])
@verify_token
def get_user_info():
    """Get current user information"""
    try:
        user = auth.get_user(request.user['uid'])
        return jsonify({
            'uid': user.uid,
            'email': user.email,
            'displayName': user.display_name,
            'photoURL': user.photo_url,
            'emailVerified': user.email_verified
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/pois', methods=['POST'])
def get_pois():
    """Get Points of Interest near a location using Overpass API"""
    data = request.json
    location_name = data.get('location')
    max_pois = data.get('max_pois', 5)  # Default 5 POIs
    poi_type = data.get('poi_type', 'all')  # Default all types
    
    if not location_name:
        return jsonify({'error': 'Location is required'}), 400
    
    # Validate max_pois
    try:
        max_pois = int(max_pois)
        if max_pois < 1 or max_pois > 20:
            max_pois = 5
    except:
        max_pois = 5
    
    try:
        # First, geocode the location name to get coordinates
        nominatim_url = f"https://nominatim.openstreetmap.org/search?q={location_name}&format=json&limit=1"
        headers = {'User-Agent': 'TravelWebsite/1.0'}
        
        geocode_response = requests.get(nominatim_url, headers=headers, timeout=10)
        
        if geocode_response.status_code != 200:
            return jsonify({'error': f'Geocoding failed: {geocode_response.status_code}'}), 500
        
        try:
            geocode_data = geocode_response.json()
        except ValueError:
            return jsonify({'error': 'Invalid response from geocoding service'}), 500
        
        if not geocode_data:
            return jsonify({'error': 'Location not found'}), 404
        
        lat = float(geocode_data[0]['lat'])
        lon = float(geocode_data[0]['lon'])
        
        # Build Overpass query based on POI type
        overpass_url = "https://overpass-api.de/api/interpreter"
        
        # Define query parts based on poi_type
        query_parts = []
        if poi_type == 'all':
            query_parts = [
                f'node["tourism"](around:3000,{lat},{lon});',
                f'node["historic"](around:3000,{lat},{lon});',
                f'node["amenity"="restaurant"](around:3000,{lat},{lon});',
                f'node["amenity"="cafe"](around:3000,{lat},{lon});'
            ]
        elif poi_type == 'cafe':
            query_parts = [f'node["amenity"="cafe"](around:3000,{lat},{lon});']
        elif poi_type == 'restaurant':
            query_parts = [f'node["amenity"="restaurant"](around:3000,{lat},{lon});']
        elif poi_type == 'resort' or poi_type == 'hotel':
            query_parts = [
                f'node["tourism"="hotel"](around:3000,{lat},{lon});',
                f'node["tourism"="resort"](around:3000,{lat},{lon});'
            ]
        elif poi_type == 'viewpoint' or poi_type == 'scenic':
            query_parts = [
                f'node["tourism"="viewpoint"](around:3000,{lat},{lon});',
                f'node["natural"="peak"](around:3000,{lat},{lon});'
            ]
        elif poi_type == 'museum':
            query_parts = [
                f'node["tourism"="museum"](around:3000,{lat},{lon});',
                f'node["tourism"="gallery"](around:3000,{lat},{lon});'
            ]
        elif poi_type == 'attraction':
            query_parts = [
                f'node["tourism"="attraction"](around:3000,{lat},{lon});',
                f'node["tourism"="theme_park"](around:3000,{lat},{lon});'
            ]
        elif poi_type == 'monument':
            query_parts = [
                f'node["historic"](around:3000,{lat},{lon});',
                f'node["tourism"="monument"](around:3000,{lat},{lon});'
            ]
        elif poi_type == 'park':
            query_parts = [
                f'node["leisure"="park"](around:3000,{lat},{lon});',
                f'node["leisure"="garden"](around:3000,{lat},{lon});'
            ]
        else:
            # Default to all if unknown type
            query_parts = [
                f'node["tourism"](around:3000,{lat},{lon});',
                f'node["historic"](around:3000,{lat},{lon});',
                f'node["amenity"="restaurant"](around:3000,{lat},{lon});',
                f'node["amenity"="cafe"](around:3000,{lat},{lon});'
            ]
        
        query_nodes = '\n          '.join(query_parts)
        overpass_query = f"""
        [out:json][timeout:25];
        (
          {query_nodes}
        );
        out body {max_pois + 5};
        """
        
        pois = []
        
        try:
            overpass_response = requests.post(overpass_url, data={'data': overpass_query}, timeout=30)
            
            if overpass_response.status_code == 200:
                try:
                    overpass_data = overpass_response.json()
                    
                    # Process POIs
                    for element in overpass_data.get('elements', []):
                        if len(pois) >= max_pois:
                            break
                            
                        poi_lat = element.get('lat')
                        poi_lon = element.get('lon')
                        tags = element.get('tags', {})
                        
                        name = tags.get('name', tags.get('amenity', 'Unnamed Location'))
                        
                        # Skip unnamed locations without useful info
                        if name == 'Unnamed Location' and not tags.get('tourism') and not tags.get('historic'):
                            continue
                        
                        # Calculate distance from original location
                        distance = calculate_distance(lat, lon, poi_lat, poi_lon)
                        
                        poi_type = tags.get('tourism', tags.get('historic', tags.get('amenity', 'place')))
                        
                        poi_info = {
                            'name': name,
                            'lat': poi_lat,
                            'lon': poi_lon,
                            'distance_km': round(distance, 2),
                            'type': poi_type
                        }
                        pois.append(poi_info)
                except ValueError:
                    pass  # Will use fallback below
        except requests.exceptions.Timeout:
            pass  # Will use fallback below
        except Exception:
            pass  # Will use fallback below
        
        # If Overpass fails or returns no results, use Nominatim for nearby places
        if len(pois) < min(3, max_pois):
            try:
                # Adjust search queries based on poi_type
                if poi_type != 'all':
                    search_queries = [poi_type]
                else:
                    search_queries = ['restaurant', 'cafe', 'hotel', 'museum', 'park']
                
                for query in search_queries:
                    if len(pois) >= max_pois:
                        break
                    
                    nearby_url = f"https://nominatim.openstreetmap.org/search?q={query}+near+{location_name}&format=json&limit=2"
                    nearby_response = requests.get(nearby_url, headers=headers, timeout=10)
                    
                    if nearby_response.status_code == 200:
                        nearby_data = nearby_response.json()
                        for item in nearby_data:
                            if len(pois) >= max_pois:
                                break
                            
                            poi_lat = float(item['lat'])
                            poi_lon = float(item['lon'])
                            distance = calculate_distance(lat, lon, poi_lat, poi_lon)
                            
                            # Only include if within 5km
                            if distance <= 5:
                                poi_info = {
                                    'name': item.get('display_name', query.title()),
                                    'lat': poi_lat,
                                    'lon': poi_lon,
                                    'distance_km': round(distance, 2),
                                    'type': query
                                }
                                pois.append(poi_info)
            except Exception:
                pass  # If fallback fails, continue with whatever we have
        
        return jsonify({
            'location': {
                'name': geocode_data[0].get('display_name'),
                'lat': lat,
                'lon': lon
            },
            'pois': pois
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/weather', methods=['POST'])
def get_weather():
    """Get weather information for a location"""
    data = request.json
    location_name = data.get('location')
    lat = data.get('lat')
    lon = data.get('lon')
    
    if not location_name and not (lat and lon):
        return jsonify({'error': 'Location is required'}), 400
    
    try:
        # Get weather data from OpenWeather API using coordinates if available
        if lat and lon:
            weather_url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"
        else:
            weather_url = f"http://api.openweathermap.org/data/2.5/weather?q={location_name}&appid={OPENWEATHER_API_KEY}&units=metric"
        
        weather_response = requests.get(weather_url, timeout=10)
        
        try:
            weather_data = weather_response.json()
        except ValueError:
            return jsonify({'error': 'Invalid response from weather service'}), 500
        
        if weather_response.status_code != 200:
            return jsonify({'error': weather_data.get('message', 'Weather data not found')}), 404
        
        weather_info = {
            'temperature': weather_data['main']['temp'],
            'feels_like': weather_data['main']['feels_like'],
            'humidity': weather_data['main']['humidity'],
            'description': weather_data['weather'][0]['description'],
            'icon': weather_data['weather'][0]['icon'],
            'wind_speed': weather_data['wind']['speed'],
            'location': weather_data['name']
        }
        
        return jsonify(weather_info)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/translate', methods=['POST'])
def translate_text():
    """Translate text from English to Vietnamese"""
    data = request.json
    text = data.get('text')
    
    if not text:
        return jsonify({'error': 'Text is required'}), 400
    
    try:
        # Translate from English to Vietnamese
        import time
        time.sleep(0.5)  # Small delay to avoid rate limiting
        translation = translator.translate(text, src='en', dest='vi')
        
        return jsonify({
            'original': text,
            'translated': translation.text,
            'source_lang': 'en',
            'dest_lang': 'vi'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def calculate_distance(lat1, lon1, lat2, lon2):
    """Calculate distance between two coordinates using Haversine formula"""
    from math import radians, sin, cos, sqrt, atan2
    
    R = 6371  # Earth's radius in kilometers
    
    lat1_rad = radians(lat1)
    lat2_rad = radians(lat2)
    delta_lat = radians(lat2 - lat1)
    delta_lon = radians(lon2 - lon1)
    
    a = sin(delta_lat/2)**2 + cos(lat1_rad) * cos(lat2_rad) * sin(delta_lon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    distance = R * c
    
    return distance

if __name__ == '__main__':
    app.run(debug=True, port=5000)
