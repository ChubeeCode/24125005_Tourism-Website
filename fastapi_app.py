"""
FastAPI Backend with Hugging Face Integration
Travel Website AI-Powered Backend with Function Calling
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import torch
from transformers import pipeline
import httpx
import os
from dotenv import load_dotenv
import uvicorn
import json
import re

load_dotenv()

app = FastAPI(
    title="Travel Website AI Backend",
    description="AI-powered travel assistant using Hugging Face Function Calling",
    version="3.0.0"
)

# Initialize Hugging Face pipeline with SmolLM2 for Function Calling
try:
    model_id = "HuggingFaceTB/SmolLM2-1.7B-Instruct"
    generator = pipeline(
        "text-generation", 
        model=model_id, 
        device_map="auto",
        torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32
    )
    print(f"✅ Model loaded: {model_id}")
except Exception as e:
    print(f"⚠️ Warning: Could not load model. Falling back to regex parser. Error: {e}")
    generator = None

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Hugging Face API Configuration
HF_API_KEY = os.getenv("HUGGING_FACE_API_KEY", "")
HF_API_BASE = "https://api-inference.huggingface.co/models"

# Request/Response Models
class ChatRequest(BaseModel):
    message: str
    conversation_history: Optional[List[dict]] = []

class TranslationRequest(BaseModel):
    text: str
    source_lang: str = "en"
    target_lang: str = "vi"

class ImageAnalysisRequest(BaseModel):
    image_url: str

class TravelRecommendationRequest(BaseModel):
    destination: str
    preferences: List[str]
    budget: Optional[str] = "medium"

class SentimentRequest(BaseModel):
    text: str

class QueryParseRequest(BaseModel):
    query: str

# Helper function for Hugging Face API calls
async def query_huggingface(model: str, payload: dict):
    """Query Hugging Face Inference API"""
    headers = {}
    if HF_API_KEY:
        headers["Authorization"] = f"Bearer {HF_API_KEY}"
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.post(
                f"{HF_API_BASE}/{model}",
                headers=headers,
                json=payload
            )
            if response.status_code != 200:
                error_msg = f"Hugging Face API error: {response.status_code}"
                try:
                    error_detail = response.json()
                    error_msg = error_detail.get('error', error_msg)
                except:
                    pass
                raise HTTPException(status_code=response.status_code, detail=error_msg)
            return response.json()
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"API call failed: {str(e)}")

# POI Type Mapping - Map natural language to backend categories
POI_TYPE_MAPPING = {
    # Cafe keywords (Vietnamese & English)
    'cafe': ['cafe', 'cà phê', 'coffee', 'quán cafe', 'quán cà phê', 'coffee shop'],
    
    # Restaurant keywords
    'restaurant': ['restaurant', 'nhà hàng', 'quán ăn', 'dining', 'eatery', 'food place', 'quán cơm'],
    
    # Resort/Hotel keywords
    'resort': ['resort', 'hotel', 'khách sạn', 'khu nghỉ dưỡng', 'accommodation', 'lodging'],
    
    # Viewpoint/Scenic keywords
    'viewpoint': ['viewpoint', 'scenic', 'điểm ngắm', 'view đẹp', 'cảnh đẹp', 'panorama', 'vista'],
    
    # Museum keywords
    'museum': ['museum', 'bảo tàng', 'gallery', 'triển lãm', 'exhibition'],
    
    # Park keywords
    'park': ['park', 'công viên', 'garden', 'vườn', 'green space', 'botanical'],
    
    # Monument/Historic keywords
    'monument': ['monument', 'historic', 'di tích', 'lịch sử', 'heritage', 'tượng đài', 'kỷ niệm chương'],
    
    # Attraction keywords
    'attraction': ['attraction', 'điểm tham quan', 'tourist spot', 'theme park', 'công viên giải trí', 'khu vui chơi'],
    
    # Default to 'all' if uncertain
    'all': ['all', 'tất cả', 'any', 'anything', 'bất kỳ', 'địa điểm']
}

def normalize_poi_type(raw_type: str) -> str:
    """
    Normalize user's natural language POI type to backend category
    Returns: 'cafe', 'restaurant', 'resort', 'viewpoint', 'museum', 'park', 'monument', 'attraction', or 'all'
    """
    if not raw_type:
        return 'all'
    
    raw_type_lower = raw_type.lower().strip()
    
    # Check each category's keywords
    for category, keywords in POI_TYPE_MAPPING.items():
        for keyword in keywords:
            if keyword in raw_type_lower:
                return category
    
    # Default to 'all' if no match found
    return 'all'

# API Endpoints

@app.get("/")
async def root():
    """API Root - Health Check"""
    return {
        "status": "online",
        "service": "Travel Website AI Backend",
        "version": "3.0.0",
        "features": [
            "AI Travel Chatbot",
            "Smart Translation",
            "POI Query Parsing with Function Calling",
            "Travel Recommendations",
            "Review Sentiment Analysis"
        ]
    }

@app.post("/api/ai/chat")
async def ai_chat(request: ChatRequest):
    """
    AI Travel Assistant Chatbot
    Uses: facebook/blenderbot-400M-distill or similar conversational model
    """
    try:
        # Using BlenderBot for conversational AI
        model = "facebook/blenderbot-400M-distill"
        
        # Build conversation context
        context = " ".join([msg.get("content", "") for msg in request.conversation_history[-3:]])
        full_message = f"{context} {request.message}" if context else request.message
        
        result = await query_huggingface(model, {
            "inputs": full_message,
            "parameters": {
                "max_length": 200,
                "min_length": 20,
                "temperature": 0.7
            }
        })
        
        response_text = result[0]["generated_text"] if isinstance(result, list) else result.get("generated_text", "")
        
        return {
            "response": response_text,
            "model": model,
            "timestamp": None
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat error: {str(e)}")

@app.post("/api/ai/translate")
async def ai_translate(request: TranslationRequest):
    """
    Advanced AI Translation
    Uses: Helsinki-NLP/opus-mt models
    """
    try:
        # Select translation model based on language pair
        lang_pair = f"{request.source_lang}-{request.target_lang}"
        model = f"Helsinki-NLP/opus-mt-{lang_pair}"
        
        result = await query_huggingface(model, {
            "inputs": request.text
        })
        
        translation = result[0]["translation_text"] if isinstance(result, list) else result.get("translation_text", "")
        
        return {
            "original": request.text,
            "translated": translation,
            "source_lang": request.source_lang,
            "target_lang": request.target_lang,
            "model": model
        }
    except Exception as e:
        # Fallback to basic translation if specific model not available
        raise HTTPException(status_code=500, detail=f"Translation error: {str(e)}")

@app.post("/api/ai/image-analyze")
async def analyze_image(request: ImageAnalysisRequest):
    """
    Image Recognition for Travel Photos
    Uses: google/vit-base-patch16-224 or similar vision model
    """
    try:
        model = "google/vit-base-patch16-224"
        
        # Download image and analyze
        async with httpx.AsyncClient() as client:
            img_response = await client.get(request.image_url)
            img_data = img_response.content
        
        # Note: For image analysis, we'd typically send the image data
        # This is a simplified example
        result = await query_huggingface(model, {
            "inputs": request.image_url  # Some models accept URLs
        })
        
        return {
            "labels": result if isinstance(result, list) else [result],
            "model": model,
            "image_url": request.image_url
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Image analysis error: {str(e)}")

@app.post("/api/ai/recommend")
async def travel_recommendations(request: TravelRecommendationRequest):
    """
    AI-Powered Travel Recommendations
    Uses text generation model to suggest activities, restaurants, etc.
    """
    try:
        model = "google/flan-t5-base"
        
        prompt = f"""As a travel expert, suggest 5 great {', '.join(request.preferences)} 
        for someone visiting {request.destination} with a {request.budget} budget. 
        Provide specific names and brief descriptions."""
        
        result = await query_huggingface(model, {
            "inputs": prompt,
            "parameters": {
                "max_length": 300,
                "temperature": 0.8
            }
        })
        
        recommendations = result[0]["generated_text"] if isinstance(result, list) else result.get("generated_text", "")
        
        return {
            "destination": request.destination,
            "preferences": request.preferences,
            "budget": request.budget,
            "recommendations": recommendations,
            "model": model
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recommendation error: {str(e)}")

@app.post("/api/ai/sentiment")
async def analyze_sentiment(request: SentimentRequest):
    """
    Sentiment Analysis for Reviews
    Uses: distilbert-base-uncased-finetuned-sst-2-english
    """
    try:
        model = "distilbert-base-uncased-finetuned-sst-2-english"
        
        result = await query_huggingface(model, {
            "inputs": request.text
        })
        
        return {
            "text": request.text,
            "sentiment": result[0] if isinstance(result, list) else result,
            "model": model
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Sentiment analysis error: {str(e)}")

# Python function that will be exposed as a tool
def find_pois(location: str, number_of_pois: int, poi_type: str) -> Dict[str, Any]:
    """
    Finds points of interest based on location, count, and category.
    
    Args:
        location: The city or place name (e.g., "Paris", "Vĩnh Long", "Tokyo")
        number_of_pois: Number of POIs to find (1-20)
        poi_type: Type of POI (cafe, restaurant, resort, hotel, viewpoint, museum, park, monument, attraction, or all)
    
    Returns:
        Dictionary with extracted parameters for POI search
    """
    return {
        "location": location,
        "max_pois": min(max(number_of_pois, 1), 20),  # Clamp between 1-20
        "poi_type": poi_type.lower()
    }

# Fallback regex parser (backup if model fails)
def regex_parse_query(query: str) -> Dict[str, Any]:
    """Enhanced regex parser as fallback - uses same POI type mapping"""
    query_lower = query.lower()
    
    # Extract number
    number_match = re.search(r'(\d+)', query)
    max_pois = int(number_match.group(1)) if number_match else 5
    
    # Extract POI type using keywords
    detected_type = "all"
    
    # Use the same mapping as normalize_poi_type
    for category, keywords in POI_TYPE_MAPPING.items():
        for keyword in keywords:
            if keyword in query_lower:
                detected_type = category
                break
        if detected_type != "all":
            break
    
    # Extract location (after prepositions)
    location = ""
    location_patterns = [
        r'(?:ở|tại|in|at|near)\s+([a-zA-ZÀ-ỹ\s]+?)(?:\s*$|[,.\?])',
        r'([A-ZÀ-Ỹ][a-zà-ỹ]+(?:\s+[A-ZÀ-Ỹ][a-zà-ỹ]+)*)'
    ]
    
    for pattern in location_patterns:
        match = re.search(pattern, query)
        if match:
            location = match.group(1).strip()
            # Clean location from type keywords
            for keywords_list in POI_TYPE_MAPPING.values():
                for keyword in keywords_list:
                    location = location.replace(keyword, '')
            location = ' '.join(location.split())  # Normalize whitespace
            if location and len(location) > 2:
                break
    
    return {
        "location": location,
        "max_pois": min(max(max_pois, 1), 20),
        "poi_type": detected_type  # Already normalized from POI_TYPE_MAPPING keys
    }

@app.post("/api/ai/parse-query")
async def parse_travel_query(request: QueryParseRequest):
    """
    Parse travel query using Function Calling with Hugging Face SmolLM2
    Falls back to regex if model unavailable
    """
    try:
        # Try Function Calling with SmolLM2
        if generator is not None:
            tools = [find_pois]
            
            # Create system and user messages
            messages = [
                {
                    "role": "system",
                    "content": "You are a travel assistant. When users ask about finding places, use the find_pois tool. Extract location, number of POIs, and type from their message."
                },
                {
                    "role": "user",
                    "content": request.query
                }
            ]
            
            # Apply chat template with tools
            try:
                prompt = generator.tokenizer.apply_chat_template(
                    messages,
                    tools=tools,
                    add_generation_prompt=True,
                    tokenize=False
                )
                
                # Generate response
                outputs = generator(
                    prompt,
                    max_new_tokens=128,
                    return_full_text=False,
                    temperature=0.3,
                    do_sample=True
                )
                
                response_content = outputs[0]['generated_text']
                
                # Try to extract tool call from response
                # Format: <tool_call>{"name": "find_pois", "arguments": {...}}</tool_call>
                tool_call_match = re.search(r'<tool_call>(.*?)</tool_call>', response_content, re.DOTALL)
                
                if tool_call_match:
                    tool_call_json = tool_call_match.group(1).strip()
                    tool_call_data = json.loads(tool_call_json)
                    
                    if tool_call_data.get("name") == "find_pois":
                        args = tool_call_data.get("arguments", {})
                        raw_poi_type = args.get("poi_type", "all")
                        
                        # Normalize POI type to backend category
                        normalized_type = normalize_poi_type(raw_poi_type)
                        
                        result = find_pois(
                            location=args.get("location", ""),
                            number_of_pois=args.get("number_of_pois", 5),
                            poi_type=normalized_type
                        )
                        
                        return {
                            "success": True,
                            "method": "function_calling",
                            **result,
                            "raw_poi_type": raw_poi_type,  # Original from AI
                            "normalized_poi_type": normalized_type,  # After mapping
                            "raw_response": response_content
                        }
                
                # If no tool call found, try to extract JSON directly
                json_match = re.search(r'\{[^}]+\}', response_content)
                if json_match:
                    parsed = json.loads(json_match.group())
                    if "location" in parsed or "number_of_pois" in parsed:
                        raw_poi_type = parsed.get("poi_type", "all")
                        normalized_type = normalize_poi_type(raw_poi_type)
                        
                        result = find_pois(
                            location=parsed.get("location", ""),
                            number_of_pois=parsed.get("number_of_pois", 5),
                            poi_type=normalized_type
                        )
                        return {
                            "success": True,
                            "method": "json_extraction",
                            **result,
                            "raw_poi_type": raw_poi_type,
                            "normalized_poi_type": normalized_type,
                            "raw_response": response_content
                        }
            
            except Exception as model_error:
                print(f"⚠️ Model inference failed: {model_error}")
                # Fall through to regex parser
        
        # Fallback to regex parser
        result = regex_parse_query(request.query)
        # Normalize the regex-extracted POI type as well
        result["poi_type"] = normalize_poi_type(result["poi_type"])
        
        return {
            "success": True,
            "method": "regex_fallback",
            **result,
            "raw_response": "Used enhanced regex parser with POI type normalization"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Query parsing error: {str(e)}")

@app.get("/api/ai/models")
async def list_models():
    """List available AI models"""
    return {
        "chatbot": "facebook/blenderbot-400M-distill",
        "translation": "Helsinki-NLP/opus-mt-en-vi",
        "image_recognition": "google/vit-base-patch16-224",
        "text_generation": "google/flan-t5-base",
        "sentiment_analysis": "distilbert-base-uncased-finetuned-sst-2-english"
    }

if __name__ == "__main__":
    # Start ngrok tunnel if enabled
    USE_NGROK = os.getenv("USE_NGROK", "false").lower() == "true"
    
    if USE_NGROK:
        try:
            from pyngrok import ngrok
            import time
            
            # Get ngrok authtoken from environment
            ngrok_token = os.getenv("NGROK_AUTHTOKEN")
            if ngrok_token:
                ngrok.set_auth_token(ngrok_token)
            
            # Kill any existing ngrok processes
            try:
                ngrok.kill()
                time.sleep(1)
            except:
                pass
            
            # Create tunnel with retry
            max_retries = 3
            for attempt in range(max_retries):
                try:
                    print(f"🔄 Attempting to create ngrok tunnel (attempt {attempt + 1}/{max_retries})...")
                    public_url = ngrok.connect(8000, bind_tls=True)
                    print(f"🌐 Ngrok tunnel created: {public_url}")
                    print(f"📡 FastAPI AI Backend is now accessible publicly!")
                    print(f"🔗 Public URL: {public_url}/docs")
                    break
                except Exception as retry_error:
                    if attempt < max_retries - 1:
                        print(f"⚠️ Attempt {attempt + 1} failed: {retry_error}")
                        print(f"   Retrying in 2 seconds...")
                        time.sleep(2)
                    else:
                        raise retry_error
                        
        except ImportError:
            print("⚠️ pyngrok not installed. Install with: pip install pyngrok")
            print("   Running without tunnel...")
        except Exception as e:
            print(f"⚠️ Could not create ngrok tunnel: {e}")
            print("   Running without tunnel...")
            print("   💡 Tip: Check your internet connection or try running: ngrok config add-authtoken YOUR_TOKEN")
    
    # Run FastAPI server
    uvicorn.run(
        "fastapi_app:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
