#!/usr/bin/env python3
"""
Simple test script for meal analysis
"""

import base64
import requests
import os

# Your OpenAI API key
API_KEY = os.getenv('OPENAI_API_KEY', 'your-openai-api-key-here')

def test_meal_analysis():
    """Test meal analysis with a simple image"""
    
    # Use a sample image path - replace with your own
    image_path = '/Users/phill/Downloads/istockphoto-1325172440-612x612.jpg'
    
    print(f"🍽️ Testing with: {image_path}")
    
    # Read and encode image
    with open(image_path, 'rb') as image_file:
        image_data = image_file.read()
        image_base64 = base64.b64encode(image_data).decode('utf-8')
        print(f"✅ Image loaded: {len(image_data)} bytes")
    
    # Prepare OpenAI API request
    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'Content-Type': 'application/json'
    }
    
    payload = {
        "model": "gpt-4o",
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "Analyze this meal image and provide nutrition information including calories, ingredients, and macronutrients."
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        }
                    }
                ]
            }
        ],
        "max_tokens": 1000
    }
    
    # Make request
    print("🍽️ Sending to OpenAI...")
    response = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=payload)
    
    print(f"📥 Status: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        analysis = result['choices'][0]['message']['content']
        print("✅ SUCCESS!")
        print("=" * 50)
        print(analysis)
        print("=" * 50)
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    test_meal_analysis()