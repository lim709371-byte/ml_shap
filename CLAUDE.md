# CLAUDE.md - AI Assistant Guide for ml_shap

## Project Overview

**마음온 Neulbom (See your Mind, Heal your Day)** - A Korean-language Django web application for workplace stress prediction using machine learning with SHAP (SHapley Additive exPlanations) for model interpretability.

**Target Audience:** Korean-speaking workers, particularly those dealing with fertility-related workplace stress.

### Three Core Applications

| App | Name | Purpose | Status |
|-----|------|---------|--------|
| `ml_app_survey` | 온설 (Onsol) | Stress prediction survey with ML & SHAP | **Active** |
| `ml_app_diary` | 온기 (Ongi) | Emotion diary | Placeholder |
| `ml_app_chatbot` | 온화 (Onhwa) | Empathy chatbot | Placeholder |

---

## Quick Start Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run development server
python manage.py runserver

# Apply database migrations
python manage.py migrate

# Run tests
python manage.py test

# Create admin user
python manage.py createsuperuser
```

---

## Project Structure

```
ml_shap/
├── manage.py                      # Django CLI entry point
├── requirements.txt               # 135+ Python dependencies
├── db.sqlite3                     # SQLite database (dev only)
│
├── ml_shap_project/               # Django project configuration
│   ├── settings.py                # Main settings (Korean locale, DEBUG=True)
│   ├── urls.py                    # Root URL routing
│   ├── wsgi.py / asgi.py          # Server interfaces
│   └── templates/
│       └── index.html             # Landing page with 3 app buttons
│
├── ml_app_survey/                 # Main survey application
│   ├── views.py                   # survey_view, survey_result_view
│   ├── forms.py                   # Dynamic 40-question form
│   ├── predict.py                 # ML prediction + SHAP visualization
│   ├── urls.py                    # App URL routes
│   ├── ml/                        # Machine Learning assets
│   │   ├── voting_clf_soft.pkl    # Main ensemble model (Soft Voting)
│   │   ├── voting_clf_hard.pkl    # Alternative Hard Voting model
│   │   ├── logistic_regression_model.pkl  # For SHAP explanations
│   │   ├── svc_model.pkl          # Support Vector Classifier
│   │   ├── scaler.pkl             # StandardScaler for features
│   │   ├── final_feature_order.json      # 40 features in order
│   │   ├── codebook_kor.json      # Korean feature labels
│   │   └── dataset.csv            # Training dataset (310 rows)
│   ├── static/images/             # Character images (온설, 온화)
│   └── templates/ml_app_survey/
│       ├── base.html              # Base template
│       ├── survey.html            # 40-question Likert form
│       ├── survey_result.html     # Results with SHAP chart
│       └── shap_detail.html       # Detailed SHAP analysis
│
├── ml_app_diary/                  # Placeholder - emotion diary
├── ml_app_chatbot/                # Placeholder - empathy chatbot
└── data/
    └── dataset.csv                # Copy of training data
```

---

## Key Technologies

### Backend
- **Django 5.2.7** - Web framework
- **Django REST Framework 3.16.1** - API support
- **SQLite3** - Development database

### Machine Learning
- **scikit-learn 1.7.2** - Models (LogisticRegression, SVC, VotingClassifier)
- **SHAP 0.49.1** - Model interpretability
- **XGBoost 2.0.3** - Gradient boosting
- **pandas 2.3.3 / numpy 2.3.4** - Data processing

### LLM Integration (for chatbot)
- **langchain 1.0.3** - LLM orchestration
- **google-genai 1.47.0** - Google AI API
- **chromadb 1.3.0** - Vector database

### Visualization
- **matplotlib 3.10.7** - Charts with Korean font support (Malgun Gothic)

---

## Architecture & Data Flow

### Survey Flow
```
1. User visits /survey/
2. survey_view() renders 40-question form
3. POST submission validates form
4. Values stored in request.session["survey_inputs"]
5. Redirect to /survey/result/
6. survey_result_view() calls getPrediction()
7. Results displayed with SHAP visualization
```

### ML Prediction Pipeline (`predict.py`)
```python
def getPrediction(*user_values):
    # 1. Load models and scalers
    scaler, voting_model, lr_model, feature_order, feature_map_kor = load_objects()

    # 2. Scale input features
    X_scaled = scaler.transform(X_input)

    # 3. Predict with Soft Voting Ensemble
    y_pred = voting_model.predict(X_scaled)
    prob = voting_model.predict_proba(X_scaled)

    # 4. Generate SHAP explanation (using LR model)
    explainer = shap.LinearExplainer(lr_model, ...)
    shap_values = explainer.shap_values(X_scaled)

    # 5. Create Top-5 bar chart visualization
    # Returns: prediction, probability, base64-encoded image
```

### Stress Level Classification
| Probability Range | Label (Korean) | CSS Class |
|------------------|----------------|-----------|
| > 75% | 스트레스 아주 많음 | `level-low` |
| > 50% | 스트레스 많음 | `level-moderate` |
| > 25% | 스트레스 적음 | `level-high` |
| <= 25% | 스트레스 거의 없음 | `level-very-high` |

---

## Survey Features (40 Questions)

### Feature Categories
- **JS1-JS36**: Job Stress questions (36 items)
- **JP4-JP6**: Personal/Fertility questions (3 items)
- **Others**: Education level, Household income, Sperm quality

### Form Configuration
- Labels loaded from `codebook_kor.json`
- Feature order from `final_feature_order.json`
- Custom choices via `MANUAL_CHOICES` dict in `forms.py`
- Default: 5-point Likert scale (1-5)

---

## Code Conventions

### Python/Django
- **snake_case** for Python variables and functions
- **Session-based** data passing between views
- Comments in Korean throughout codebase
- Korean locale: `LANGUAGE_CODE = 'ko-kr'`, `TIME_ZONE = 'Asia/Seoul'`

### Frontend
- Inline CSS in templates
- Vanilla JavaScript for interactivity
- Korean font: Malgun Gothic

### ML Models
- Pickle format (`.pkl`) for model serialization
- StandardScaler applied before prediction
- SHAP uses LogisticRegression (simpler than ensemble for explanation)

---

## Important Files Reference

| File | Purpose |
|------|---------|
| `ml_app_survey/views.py:7` | `survey_view()` - Main form handler |
| `ml_app_survey/views.py:28` | `survey_result_view()` - Results display |
| `ml_app_survey/predict.py:46` | `getPrediction()` - ML inference |
| `ml_app_survey/predict.py:23` | `load_objects()` - Load models |
| `ml_app_survey/forms.py` | Dynamic form generation |
| `ml_shap_project/settings.py` | Django configuration |
| `ml_shap_project/urls.py` | Root URL routing |

---

## Development Notes

### Security Warnings
- `DEBUG = True` - Change for production
- `SECRET_KEY` is hardcoded - Use environment variable in production
- `ALLOWED_HOSTS = []` - Configure for deployment

### Testing
- Empty test files in all apps - Tests need implementation
- No models defined (no database migrations needed for survey)

### Matplotlib Configuration
```python
matplotlib.use("Agg")  # Headless rendering
plt.rcParams['font.family'] = 'Malgun Gothic'  # Korean font
plt.rcParams['axes.unicode_minus'] = False
```

### Font Dependency
- Requires **Malgun Gothic** font for Korean text in charts
- May need alternative font on Linux servers (e.g., NanumGothic)

---

## URL Routes

| URL | View | Name |
|-----|------|------|
| `/` | `home()` | - |
| `/admin/` | Django Admin | - |
| `/survey/` | `survey_view` | `survey` |
| `/survey/result/` | `survey_result_view` | `survey_result` |

---

## Git Commit Style

Based on commit history, this project uses Korean commit messages:
- "완전최종" (Complete Final)
- "설문 완전 완성" (Survey Complete)
- Date prefixes common (e.g., "11.19 완전최종")

---

## Future Development Areas

1. **ml_app_diary** - Implement emotion diary functionality
2. **ml_app_chatbot** - Build empathy chatbot with LangChain/Google AI
3. **Tests** - Add unit tests for views and ML predictions
4. **Production Config** - Environment variables, proper SECRET_KEY
5. **Font Handling** - Cross-platform Korean font support
