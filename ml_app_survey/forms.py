from django import forms
import os
import json

# LIKERT_CHOICES는 클래스 밖에 있어도 됩니다.
LIKERT_CHOICES = [
    (1, '1 - 전혀 그렇지 않다'),
    (2, '2 - 그렇지 않다'),
    (3, '3 - 보통이다'),
    (4, '4 - 그렇다'),
    (5, '5 - 매우 그렇다'),
]


class StressSurveyForm(forms.Form):

    # 1. 폼 클래스가 상단에 정의됩니다. (필드 없음)

    # 2. 폼이 생성될 때마다(views.py에서) 이 __init__ 함수가 호출됩니다.
    def __init__(self, *args, **kwargs):
        # 3. 부모 클래스(forms.Form)의 초기화 함수를 먼저 실행
        super().__init__(*args, **kwargs)

        # 4. 파일 경로 및 JSON 로드 로직을 __init__ 안으로 이동
        #    (이렇게 하면 매번 경로를 정확히 계산합니다)
        try:
            BASE_DIR = os.path.dirname(os.path.abspath(__file__))
            MODEL_DIR = os.path.join(BASE_DIR, "ml")
            FEATURE_PATH = os.path.join(MODEL_DIR, "final_feature_order.json")
            CODEBOOK_PATH = os.path.join(MODEL_DIR, "codebook_kor.json")

            with open(FEATURE_PATH, "r", encoding="utf-8") as f:
                FEATURE_NAMES = json.load(f)

            with open(CODEBOOK_PATH, "r", encoding="utf-8") as f:
                FEATURE_MAP_KOR = json.load(f)

            # 5. 폼 필드를 동적으로 생성합니다.
            #    (중요!) 'self.fields[code]'를 사용해야 합니다.
            for code in FEATURE_NAMES:
                self.fields[code] = forms.ChoiceField(
                    label=FEATURE_MAP_KOR.get(code, code),
                    choices=LIKERT_CHOICES,
                    widget=forms.RadioSelect,
                    required=True
                )

        except FileNotFoundError:
            # 6. (선택적) 파일을 못 찾을 경우의 방어 코드
            print(f"Error: JSON files not found in {MODEL_DIR}. Form will be empty.")
            # 실제 운영 시에는 로깅(logging)을 사용하는 것이 좋습니다.
            pass
        except Exception as e:
            print(f"An error occurred during form initialization: {e}")
            pass