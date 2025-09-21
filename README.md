# Plates Meal Analyzer

A professional meal analysis app that uses OpenAI's GPT-4 Vision API to analyze food photos and provide detailed nutrition information.

## 🍽️ Features

- **AI-Powered Analysis**: Uses OpenAI GPT-4 Vision to analyze meal photos
- **Detailed Nutrition Info**: Calories, ingredients, macronutrients, vitamins
- **Modern Web Interface**: Clean, responsive design with drag & drop upload
- **Real-time Processing**: Instant analysis with loading states and notifications
- **Multiple Formats**: Supports JPG, PNG, GIF image formats

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- OpenAI API key

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/humanizertextxyz/plates-meal-analyzer.git
   cd plates-meal-analyzer
   ```

2. **Set up virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Add your OpenAI API key:**
   ```bash
   export OPENAI_API_KEY="your-openai-api-key-here"
   ```
   Or create a `.env` file with your API key.

### Running the App

1. **Start the backend API:**
   ```bash
   python meal_api.py
   ```
   The API will be available at `http://localhost:5001`

2. **Open the web interface:**
   ```bash
   open meal-analyzer.html
   ```
   Or open `meal-analyzer.html` in your browser

3. **Upload a meal photo and click "Analyze Meal"!**

## 🧪 Testing

### Direct Script Testing

Test the analysis directly with Python scripts:

```bash
# Test with a specific image
python simple_test.py

# Test with any image in the directory
python test_meal_analysis.py
```

## 📁 Project Structure

```
plates-meal-analyzer/
├── meal-analyzer.html          # Main web interface
├── meal_api.py                 # Flask backend API
├── simple_test.py              # Direct testing script
├── test_meal_analysis.py       # Comprehensive test script
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🔧 API Endpoints

- `GET /health` - Health check
- `POST /save-temp` - Save uploaded image temporarily
- `POST /run-analysis` - Run meal analysis
- `POST /cleanup` - Clean up temporary files

## 🎨 Web Interface Features

- **Drag & Drop Upload**: Easy image upload with visual feedback
- **Smart Notifications**: Real-time status updates
- **Loading States**: Progress indicators during analysis
- **Error Handling**: Clear error messages and recovery
- **Responsive Design**: Works on desktop and mobile

## 🤖 AI Analysis Output

The app provides detailed nutrition analysis including:

1. **Total Estimated Calories**
2. **Main Ingredients/Foods** - All visible foods
3. **Macronutrient Breakdown** - Carbs, protein, fat
4. **Vitamins & Minerals** - Notable nutrients
5. **Health Tips** - Recommendations and notes
6. **Portion Size** - Serving size estimates

## 🛠️ Development

### Backend Development
- Flask-based API server
- OpenAI GPT-4 Vision integration
- Temporary file management
- Error handling and logging

### Frontend Development
- Pure HTML/CSS/JavaScript
- No frameworks required
- Modern ES6+ features
- Responsive design

## 📝 Usage Examples

### Web Interface
1. Open `meal-analyzer.html` in your browser
2. Drag and drop a meal photo or click to upload
3. Click "Analyze Meal" button
4. View detailed nutrition analysis

### Direct Script Usage
```python
# Modify simple_test.py to use your image
image_path = '/path/to/your/meal.jpg'
python simple_test.py
```

## 🔒 Security Notes

- API keys are loaded from environment variables
- No hardcoded secrets in the code
- Temporary files are automatically cleaned up
- No persistent storage of uploaded images

## 📄 License

This project is for the Plates fitness and meal tracking app.

---

**Ready to analyze your meals with AI! 🍽️✨**