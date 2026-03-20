# Step 01 — git init : 저장소 초기화

> **모듈 M1 · 소요 시간 5분**
> Git 저장소를 처음 만들고 상태를 확인합니다.

---

## 🎯 이 단계에서 배우는 것

- `git init` : 빈 저장소 만들기
- `git status` : 현재 상태 확인
- `.gitignore` : 버전 관리 제외 파일 설정

---

## 📋 실습 명령어 (순서대로 실행)

```bash
# 1. 작업 폴더 이동
cd step01-init

# 2. Git 저장소 초기화
git init
#    → .git/ 폴더가 생성됩니다.
#    → 이 폴더가 Git의 '데이터베이스'입니다.

# 3. 현재 상태 확인
git status
#    출력 예시:
#    On branch main
#    No commits yet
#    Untracked files:  (아직 커밋되지 않은 파일 목록)

# 4. .gitignore 확인 (이미 작성됨)
cat .gitignore
```

---

## ✅ 확인 질문

1. `.git` 폴더 안에 무엇이 들어 있을까요? `ls .git/` 로 확인해보세요.
2. `git status` 에서 "Untracked files" 가 의미하는 것은?
3. `.gitignore` 에 `*.pyc` 를 추가하는 이유는 무엇인가요?

---

## 🤖 AI 도움 요청 템플릿 (막혔을 때)

```
git init 후 .git 폴더 구조를 설명해줘.
각 파일과 폴더의 역할을 초보자도 이해할 수 있게 알려줘.
```
