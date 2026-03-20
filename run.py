"""
py-shop 시작 파일 (Step 01)
아직 아무 기능도 없는 가장 단순한 Flask 앱입니다.
Step 02에서 실제 기능을 추가합니다.
"""
from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello():
    """임시 홈 라우트 — Step 03에서 상품 API로 교체됩니다."""
    return {"message": "py-shop 서버가 실행 중입니다!", "version": "0.0.1"}


if __name__ == "__main__":
    app.run(debug=True, port=5000)
