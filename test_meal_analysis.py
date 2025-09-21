#!/usr/bin/env python3
"""
Comprehensive test script for meal analysis
"""

import base64
import requests
import os
from pathlib import Path

# Your OpenAI API key
API_KEY = os.getenv('OPENAI_API_KEY', 'your-openai-api-key-here')
OPENAI_API_URL = "https://api.openai.com/v1/chat/completions"

def analyze_meal_image(image_path):
    """
    Analyze a meal image using OpenAI Vision API
    """
    print(f"🍽️ Analyzing image: {image_path}")
    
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
                        "text": """Analyze this meal image and provide detailed nutrition information. Please include:

1. **Total Estimated Calories** - Give a reasonable calorie estimate
2. **Main Ingredients/Foods** - List all visible foods and ingredients
3. **Macronutrient Breakdown** - Estimate carbs, protein, and fat content
4. **Vitamins & Minerals** - Notable vitamins and minerals present
5. **Health Tips** - Any recommendations or health notes
6. **Portion Size** - Estimate serving size

Format your response clearly with proper sections and emojis for better readability."""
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
        "max_tokens": 1500,
        "temperature": 0.7
    }
    
    # Make request
    print("🍽️ Sending request to OpenAI API...")
    response = requests.post(OPENAI_API_URL, headers=headers, json=payload, timeout=60)
    
    print(f"📥 OpenAI response status: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        analysis = result['choices'][0]['message']['content']
        print("✅ Analysis completed successfully!")
        return analysis
    else:
        print(f"❌ OpenAI API error: {response.status_code} - {response.text}")
        return None

def main():
    """
    Main function to run the meal analysis
    """
    print("🍽️ Plates Meal Analyzer - Direct API Test")
    print("=" * 50)
    
    # List available images
    current_dir = Path(".")
    image_files = (list(current_dir.glob("*.jpg")) + list(current_dir.glob("*.JPG")) + 
                   list(current_dir.glob("*.jpeg")) + list(current_dir.glob("*.JPEG")) + 
                   list(current_dir.glob("*.png")) + list(current_dir.glob("*.PNG")))
    
    if not image_files:
        print("❌ No image files found in current directory")
        print("💡 Please add a JPG, JPEG, or PNG image file to this directory")
        return
    
    print("📁 Available images:")
    for i, img_file in enumerate(image_files, 1):
        print(f"  {i}. {img_file.name}")
    
    # Use the first image automatically
    selected_image = image_files[0]
    print(f"🎯 Using: {selected_image.name}")
    
    print(f"\n🍽️ Analyzing: {selected_image.name}")
    print("-" * 50)
    
    # Analyze the image
    analysis = analyze_meal_image(selected_image)
    
    if analysis:
        print("\n" + "=" * 50)
        print("📊 MEAL ANALYSIS RESULTS")
        print("=" * 50)
        print(analysis)
        print("=" * 50)
    else:
        print("❌ Analysis failed")

if __name__ == "__main__":
    main()