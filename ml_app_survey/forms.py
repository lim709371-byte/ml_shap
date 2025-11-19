from django import forms
import os, json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "ml")
FEATURE_PATH = os.path.join(MODEL_DIR, "final_feature_order.json")
CODEBOOK_PATH = os.path.join(MODEL_DIR, "codebook_kor.json")

# 1️⃣ feature order 로드
with open(FEATURE_PATH, "r", encoding="utf-8") as f:
    FEATURE_NAMES = json.load(f)

# 2️⃣ 한글 코드북 로드
with open(CODEBOOK_PATH, "r", encoding="utf-8") as f:
    FEATURE_MAP_KOR = json.load(f)


# ---------------------------
# 🔥 기본 Likert 선택지
# ---------------------------
LIKERT_CHOICES = [
    (1, '1 - 전혀 그렇지 않다'),
    (2, '2 - 그렇지 않다'),
    (3, '3 - 보통이다'),
    (4, '4 - 그렇다'),
    (5, '5 - 매우 그렇다'),
]


# ---------------------------
# 🔥 문항별 개별 선택지(Override)
#    ※ 문항명(label 변경 없음)
# ---------------------------
MANUAL_CHOICES = {
    FEATURE_NAMES[11]: [   # 12번째 문항
        (1, '1 - 불임 판정'),
        (2, '2 - 치료 중'),
        (3, '3 - 미검사'),
        (4, '4 - 이상 없음'),
        (5, '5 - 매우 높음'),
    ],
    FEATURE_NAMES[17]: [   # 18번째 문항
        (1, '1 - 초등학교'),
        (2, '2 - 중학교'),
        (3, '3 - 고등학교'),
        (4, '4 - 전문대학'),
        (5, '5 - 대학교 이상'),
    ]
}


class StressSurveyForm(forms.Form):

    for code in FEATURE_NAMES:

        # -------------------------
        # 🔥 문항명: codebook_kor.json 그대로 사용
        # -------------------------
        label_text = FEATURE_MAP_KOR.get(code, code)

        # -------------------------
        # 🔥 선택지: 문항별 override 적용
        # -------------------------
        if code in MANUAL_CHOICES:
            choices_to_use = MANUAL_CHOICES[code]
        else:
            choices_to_use = LIKERT_CHOICES

        locals()[code] = forms.ChoiceField(
            label=label_text,
            choices=choices_to_use,
            widget=forms.RadioSelect,
            required=True
        )

    del code
