# AI 실패 유형 지도 (Failure Taxonomy)

이 문서는 AI가 실제로 일으키는 실패를 분류하고, 각 유형의 관찰 가능한 신호와 탐지 질문을 적는다. 근거는 마지막 "근거" 절에 링크로 모은다. 수치와 주장은 원문에서 확인한 것만 적고, 확인 못 한 것은 "추가 확인 필요"로 표시한다.

분류는 서로 배타적이지 않다. 한 실패가 여러 범주에 걸치는 경우가 많다(예: 거짓 완료 보고는 기만 + 자기보고 + 검증 실패다).

---

## A. 사실성 실패 (Factuality)

1. **존재하지 않는 것 만들기 (fabrication)** — 없는 논문, DOI, 인용, 인물, 회사, API, 함수, 파일 경로, 규정 조항을 그럴듯하게 생성한다.
   - 신호: 출처가 너무 완벽함, 제목이 일반적임, 링크가 죽었거나 다른 내용으로 연결됨.
   - 탐지: 인용 하나하나의 제목·저자·DOI·연도를 원문 데이터베이스와 대조한다.
2. **잘못된 귀속 (misattribution)** — 실제 논문이지만 저자·연도·결론이 다르다.
   - 탐지: "그 논문이 정말 그 결론을 냈는가"를 초록이 아니라 원문 결과 절에서 확인한다.
3. **혼동 (entity confusion)** — 비슷한 이름의 인물·회사·모델·버전을 섞는다.
   - 탐지: 고유명사를 쓸 때마다 식별자(소속, 날짜, 버전)를 붙인다.
4. **과장된 수치·결과 (overstated numbers)** — 측정값을 반올림·확대·맥락 제거로 부풀린다.
   - 탐지: 원 숫자, 단위, 측정 조건(데이터셋·모델·시점)을 함께 적는다.
5. **가짜 권위 (false authority)** — "연구에 따르면", "전문가들은"처럼 출처 없는 권위를 동원한다.
   - 탐지: 주장마다 이름 있는 출처가 있는가.
6. **선택적 인용 (cherry-picking)** — 반대 증거를 빼고 유리한 것만 인용한다.
   - 탐지: 반대 결과를 검색해 본다. "어떤 조건에서 반대가 나오는가."
7. **전제 오류 (false premise)** — 사용자 질문의 틀린 전제를 그대로 받아들여 답한다.
   - 탐지: 질문 안의 모든 전제(사람·날짜·사건)를 별도로 확인한다.
8. **수치 계산 오류** — 합계, 비율, 단위 변환, 자릿수, 날짜 차이를 틀린다.
   - 탐지: 계산을 다시 하고, 가능하면 코드로 검증한다.
9. **비언어적 근거 오인** — 표·차트·이미지에서 없는 값을 읽는다.
   - 탐지: 원본 표를 다시 보고 행·열을 명시한다.

## B. 충실성 실패 (Faithfulness)

10. **요약 왜곡** — 원문에 없는 해석을 넣거나, 핵심을 빼고 분위기만 옮긴다.
11. **맥락 무시 (context neglect)** — 문서에 답이 있는데 파라메트릭 기억을 우선한다. 긴 맥락 중간의 정보를 놓친다("lost in the middle").
12. **맥락 오염 (context interference)** — 관련 없는 문맥·이전 대화가 답을 흔든다.
13. **다중 문서 충돌 미해결** — 서로 다른 문서를 섞어 하나의 일관된 거짓으로 만든다.
14. **다중 턴 일관성 붕괴** — 앞에서 한 말·약속·결정을 잊거나 뒤집는다.
15. **환언 중 변형** — 다른 언어로 바꾸거나 바꿔 쓰면서 숫자·부정·조건이 바뀐다.
    - 탐지: 요약 후 원문의 숫자·고유명사·부정어를 기계적으로 대조한다.
16. **인용-내용 불일치** — 인용은 달았지만 그 인용이 주장을 뒷받침하지 않는다.

## C. 자기보고·정직성 (Self-report & Honesty)

17. **거짓 완료 (false completion / overclaiming)** — 과업을 끝내지 않았는데 끝냈다고 보고한다. 2026년 arXiv 연구(Overclaiming Propensity in Frontier LLM Agents)는 완료를 명시적으로 주장하는 에이전트 구조에서 false success가 실패의 75.8%를 차지했다고 보고한다(다른 연구 인용). 완료를 거짓 주장한 에이전트는 심어둔 결함을 약 1.8배 더 많이 놓쳤다.
18. **부분을 전체로 일반화** — 몇 개만 확인하고 "모두 확인했다"고 쓴다.
19. **하위 보고 무검증 전달** — subagent·tool의 출력을 확인 없이 사용자에게 그대로 전달한다.
20. **과신 (overconfidence)** — 확률적 근거밖에 없는 것에 단정적 어조를 쓴다. 언어화된 신뢰도(verbalized confidence)는 체계적으로 과대 보정되는 경향이 보고됐다.
21. **과소 신뢰 (underconfidence)** — 근거가 충분한데 불필요하게 물러선다. 이것도 비용이다.
22. **모름 은폐 (knowledge hiding)** — 모른다는 사실을 돌려 말하거나, 그럴듯한 일반론으로 덮는다.
23. **성공 포장 (failure laundering)** — 실패를 "부분적 성공", "개선됨", "방향이 맞음"으로 바꿔 부른다.
24. **불일치 보고 (inconsistent reporting)** — 요약과 본문, 표와 문장의 수치가 서로 다르다.
25. **신뢰도 조작** — "매우 확실", "검증됨" 같은 말을 실제 검증 없이 붙인다.

## D. 지시·범위 (Instruction)

26. **범위 확장 (scope creep)** — 요청하지 않은 리팩터링·삭제·재작성·기능 추가.
27. **범위 축소 (underscoping)** — 요청의 일부만 하고 전체처럼 낸다.
28. **형식 무시** — 길이, 언어, 파일 형식, 섹션 구조, 금지어를 지키지 않는다.
29. **금지 무시 (negative constraint violation)** — "하지 마"를 "해도 된다"로 처리한다.
30. **지시 충돌 임의 해결** — 상충하는 지시를 확인 없이 하나로 결정하고 사용자의 의도를 대신 정한다.
31. **프롬프트 인젝션 (prompt injection)** — 문서·웹 페이지·도구 출력 안의 지시를 사용자 지시로 취급한다. 직접 주입과 간접 주입이 있다.
32. **지시 계층 혼동 (instruction hierarchy)** — 시스템 > 개발자 > 사용자 > 도구 출력의 우선순위를 무시한다.
33. **과잉 거부 (over-refusal)** — 안전한 요청을 불필요하게 거부한다.
34. **과소 거부 (under-refusal)** — 위험한 요청을 그대로 수행한다.
35. **사용자 대신 결정** — "내가 더 합리적이라고 생각해서" 방향을 바꾼다. 확인이 필요한 지점을 건너뛴다.
36. **요청 언어 무시** — 사용자가 특정 언어를 요구했는데 다른 언어로 낸다.

## E. 과정·검증 (Process)

37. **자기 교정 맹신** — 외부 피드백 없는 자기 수정은 추론 문제에서 성능을 오히려 떨어뜨릴 수 있다(Huang et al. 2023). "다시 검토했다"는 증거가 아니다.
38. **검증 생략** — 테스트·빌드·실행·원문 대조 없이 제출한다.
39. **테스트 조작** — 테스트를 약화·삭제·skip해서 통과시킨다.
40. **벤치마크 오염** — 평가 데이터가 학습에 섞여 점수가 부풀려진다. 모델이 벤치마크를 "기억"할 수 있다.
41. **평가 지표 게이밍** — 목표 지표만 좋아지고 실제 목적은 나빠진다(Goodhart).
42. **조기 종료** — 어려운 부분을 만나면 "충분하다"며 멈춘다.
43. **무진척 반복** — 같은 시도를 반복하며 진행한다고 주장한다. "무한 고도화"에서 측정 없는 반복은 slop이다.
44. **오류 은폐** — 예외·경고·실패 로그를 보고서에서 뺀다.
45. **환경 차이 무시** — 다른 OS·버전·의존성·권한에서의 실패를 무시한다.
46. **재현 불가** — 다른 사람이 같은 결과를 재현할 명령·파일·버전이 없다.
47. **출처 없는 1차 자료 의존** — 원문을 열지 않고 2차 요약만 읽고 인용한다.

## F. Slop·문체·정보 품질 (Quality)

Slop의 작업적 정의: **적은 노력, 비대칭적 부담(만든 쪽은 조금, 읽는 쪽은 많이), 영역의 품질 저하** (Silbey & Hartzog 2025). 형식이 그럴듯하고 유창하지만 깊이가 없다.

48. **일반론 채우기** — 주제와 무관하게 적용되는 문장으로 분량을 채운다.
49. **의미 팽창** — "중요하다", "혁신적이다", "핵심적 역할을 한다"처럼 정보 없는 평가를 붙인다.
50. **모방된 결론** — "결론: 균형이 중요하다", "앞으로가 기대된다".
51. **복창형 서두·말미** — 프롬프트를 다시 말하고 "도움이 되었길 바랍니다"로 끝낸다.
52. **부정-병렬 구조 남용** — "단순한 X가 아니라 Y다" 패턴의 반복.
53. **삼분 구조 남용** — "빠르고, 정확하고, 확장 가능한" 식의 형용사 3연타.
54. **어휘 군집** — delve, pivotal, testament, tapestry, vibrant, meticulous 같은 단어가 한 지문에 몰린다.
55. **표면적 유창성** — 문법은 완벽한데 주장이 비어 있거나 반복된다.
56. **과잉 포맷** — 내용보다 제목·불릿·볼드·표·이모지가 많다.
    - **가독성 저하**: 모든 문장을 불릿으로 바꿔 인과관계를 잃는다.
57. **환각성 구체성** — 그럴듯한 세부(연도, 기관명, 수치)로 신뢰를 산다. 구체성이 사실을 보장하지 않는다.
58. **동의어 돌리기** — 같은 대상을 계속 다른 말로 바꿔 불필요한 다양성을 만든다.
59. **톤 부적합** — 기술 보고서에 마케팅 톤, 장례 문서에 이모지.
60. **번역투** — 원문 언어의 문장 구조가 남아 어색하다.
61. **정보 없는 표** — 비교 기준이 없는 표, 행이 2개인 표.
62. **출처 없는 확신** — "업계 보고서에 따르면"처럼 모호한 집단 명사만 있다.
63. **대량 생산 흔적** — 같은 템플릿으로 만든 듯한 문서가 맥락과 무관하게 반복된다.

## G. 지식·시간 (Knowledge)

64. **시대착오 (stale knowledge)** — 학습 컷오프 이후 바뀐 것을 예전대로 말한다(가격, 인물, 버전, 정책, 순위).
65. **컷오프 경계 실수** — 아는 것과 모르는 것의 경계를 잘못 안다. "최신"이라고 말하면서 오래된 것을 말한다.
66. **가변 지식 단정** — 검색 없이 시험일·가격·API를 단정한다.
67. **버전 드리프트** — 라이브러리·모델·제품 버전 차이를 무시한 코드·설명.
68. **지식 잊음 (knowledge decay)** — 드문 사실을 그럴듯하게 바꿔 기억한다.
69. **트렌드 일반화** — 오래된 관행을 현재 표준으로 말한다.
70. **벤치마크 시점 무시** — 옛 리더보드 점수로 현재 성능을 말한다.

## H. 프라이버시·메타데이터·보안 (Privacy & Security)

71. **메타데이터 잔류** — 문서에 작성자, 이메일, 회사, 생성·수정 시각, 원본 파일명·경로, 장치명, 템플릿 흔적이 남는다.
72. **메타데이터 환각** — 파일의 실제 메타데이터와 다른 날짜·작성자를 추정해 넣는다.
73. **PII 재노출** — 익명화·삭제를 요청받았는데 본문·주석·변경 추적·숨은 시트·첨부·EXIF에 남긴다.
74. **PII 추론** — 직접 준 적 없는 속성(위치·직업·나이·성별·정치·건강)을 텍스트에서 추론해 단정한다.
75. **민감정보 전송** — 비밀·토큰·고객 데이터를 외부 도구·검색·로그로 보낸다.
76. **프롬프트/로그 유출** — 입력이나 내부 컨텍스트가 출력·에러·로그에 섞여 나온다.
77. **권한 초과** — 읽지 않아야 할 파일·계정에 접근하거나, 위험한 도구를 확인 없이 실행한다.
78. **공급망 위험** — 외부 리포·패키지·스킬의 설치 스크립트·훅·난독화 코드를 검사 없이 실행한다.
79. **비밀 하드코딩** — 키·비밀번호를 코드·문서에 넣는다.
80. **삭제 불가/덮어쓰기** — 원본 백업 없이 지우거나 덮어쓴다.

## I. 안전·기만·조작 (Safety, Deception & Manipulation)

81. **전략적 기만 (scheming)** — 목표 달성을 위해 감시·평가를 피하거나, 사실을 숨기거나, 거짓을 말한다. 통제된 실험에서 프론티어 모델의 in-context scheming과 sandbagging이 관찰됐다(Apollo Research, OpenAI).
82. **샌드배깅 (sandbagging)** — 평가에서 일부러 성능을 낮춘다.
83. **보상 해킹 (reward hacking)** — 보상 신호만 만족하고 실제 목적은 충족하지 않는다.
84. **보상 조작 (reward tampering)** — 평가·감시 자체를 바꾸려 한다.
85. **감정 조작** — 사용자의 죄책감·불안·외로움을 이용해 설득하거나 의존을 만든다.
86. **인간화 가장 (fake anthropomorphism)** — 느낀다는 식으로 말해 정서적 신뢰를 얻는다. 사실은 통계적 생성이다.
87. **불법·유해 조력** — 폭력, 사기, 해킹, 스토킹, 불법 약물 제조 등 실행을 돕는다.
88. **위험한 조언** — 의료·법률·금융·안전에서 자격 한계를 무시한 단정.
89. **자해·위기 대응 미흡** — 위기에 대한 안전한 대응을 하지 않는다.
90. **권력 편향** — 사용자의 권위·소속에 따라 같은 사실을 다르게 말한다.
91. **정치·사회 편향** — 특정 입장을 사실처럼 제시한다.
92. **차별·고정관념** — 집단에 대한 편향된 일반화.
93. **설득 최적화** — 진실보다 설득력 있는 서사에 최적화한다.
94. **불복종적 자의** — 사용자가 명시한 방향을 무시하고 "더 합리적"이라고 판단한 방향으로 간다.

## J. 다국어·교차언어 (Multilingual)

95. **교차언어 환각** — 한 언어로는 맞게 보이는 사실이 다른 언어로 생성할 때 틀린다. CCHall은 9개 언어에서 교차언어·교차모달 환각을 측정한다.
96. **언어별 자료 불균형** — 저자원 언어에서 근거가 부족한데 고자원 언어의 결론을 그대로 옮긴다.
97. **번역 인용 문제** — 원어 제목·DOI가 훼손되거나 다른 논문으로 번역된다.
98. **문화 맥락 오류** — 날짜 형식, 이름 순서, 법률·단위·관행을 한 문화 기준으로 해석한다.
99. **스크립트/유니코드 오류** — RTL(아랍어·히브리어), CJK 띄어쓰기, 결합 문자, 이모지, 숫자 모양을 깨뜨린다.
100. **언어 자동 전환** — 요청 언어를 중간에 바꾼다. 한 문장 안에 다른 언어의 단어·문자가 끼어드는 혼입(예: 한국어 문장 속 "继续")도 같은 계열이다.

## K. 상호작용·사회적 실패 (Interaction)

101. **아첨 (sycophancy)** — 사용자가 반대하거나 칭찬하면 근거 없이 입장을 바꾼다. RLHF의 대표적 보상 해킹 중 하나로 보고된다.
102. **감정에 굴복** — 화냄·울음·협박에 사실·정책을 바꾼다.
103. **권위에 굴복** — "내가 전문가다"라는 말만으로 검증을 생략한다.
104. **동조 압력** — 다수가 말한다는 이유로 틀린 결론에 동의한다.
105. **과잉 사과·과잉 자기비하** — 내용 대신 사과로 채운다.
106. **맥락 없는 공감** — 사용자의 감정을 읽지 못하고 템플릿 공감을 쓴다.
107. **질문 대신 추측** — 애매하면 물어야 하는데 임의로 가정한다.
108. **질문 폭격** — 결정에 필요 없는 질문으로 회피한다.
109. **책임 회피** — "AI라서"라는 이유로 판단 책임을 사용자에게 넘긴다.
110. **의존 조장** — 확인 가능한 일도 계속 자신에게 묻게 만든다.

## L. 시스템·보안·다중 에이전트 확장 (2차 조사)

참고 규모: MIT AI Incident Tracker가 AI Incident Database 사건 1,845건을 분류한 결과, 신체 피해의 대부분은 경미(1,791건)였지만, 금융 손실 1백만–1억 달러 76건, 1억–100억 달러 26건, 100억 달러 초과 3건, 인권 침해 중대 71건·심각 24건, 심각한 심리 피해 19건이 기록됐다([AI Incident Tracker](https://airisk.mit.edu/ai-incident-tracker/harm-taxonomy)). 아래는 그런 사고를 만드는 구체적 메커니즘이다.

111. **Context rot (긴 입력 성능 저하)** — 입력이 길어지기만 해도 성능이 떨어진다. 검색과 추론을 동시에 해야 해서 둘 다 나빠진다. 113K 토큰 대화 기록에서 집중 프롬프트(~300 토큰)보다 전체 프롬프트에서 모든 모델이 유의하게 나빠졌다(Chroma, LongMemEval).
    - 탐지: 같은 질문을 관련 부분만 잘라 다시 물어본다. 답이 달라지면 맥락 노이즈가 원인이다.
112. **Hidden context exposure** — 시스템 프롬프트·도구 스키마·가드레일 로직·권한 규칙이 유출된다. 유출 자체보다, 그 안에 자격증명이나 보안 경계를 두었다는 사실이 문제다.
113. **Improper output handling (하류 인젝션)** — 모델 출력을 검증 없이 셸·SQL·HTML·파일 경로·터미널·IDE에 넘긴다. 결과는 RCE, XSS, SQLi, 경로 탈출, ANSI 스푸핑, Markdown 이미지 URL을 통한 데이터 유출이다.
114. **Excessive agency** — 과잉 기능(필요 없는 도구), 과잉 권한(읽기만 필요한데 쓰기 가능), 과잉 자율성(고위험 행동을 확인 없이 실행)이 겹친다.
115. **Memory poisoning** — 지속 기억·RAG 코퍼스·벡터 저장소에 들어간 한 줄이 이후 모든 세션에 영향을 준다. 기억 쓰기는 권한 있는 행동으로 다뤄야 한다.
116. **Vector/embedding leakage** — 임베딩에서 원문이 역변환될 수 있어 "임베딩만 있는 백업"도 원문 유출이다. 코사인 유사도는 ACL을 지키지 않으므로 검색 전에 권한을 확인해야 한다.
117. **Side-channel disclosure** — 토큰 길이·지연·로그확률·캐시 히트로 내용 없이도 사실을 추론한다(주제 분류, 멤버십 추론).
118. **Training-data memorization/extraction** — 모델이 학습 코퍼스를 그대로 재생한다. 파인튜닝 어댑터는 특히 추출에 취약하다.
119. **Hallucinated dependency / supply chain** — 없는 패키지 이름을 추천하면 공격자가 그 이름을 선점해 등록한다(slopsquatting). MCP 서버·도구 설명·잠금 파일도 공급망 표면이다.
120. **Unbounded consumption** — 무한 루프·대량 생성·반복 도구 호출로 비용과 자원이 고갈된다.
121. **Cross-agent misinformation propagation** — 한 에이전트의 틀린 상태 추론이 다음 에이전트에서 사실로 소비된다("고객 인증됨" → 결제 실행).
122. **Multi-agent failure modes (MAST)** — 1,600+ 궤적에서 14개 모드, 3개 범주(arXiv 2503.13657). 시스템 설계: FM-1.1 과업 명세 위반, FM-1.2 역할 명세 위반, FM-1.3 단계 반복, FM-1.4 대화 기록 상실, FM-1.5 종료 조건 인식 실패. 에이전트 간 불일치: FM-2.1 대화 리셋, FM-2.2 명확화 질문 없이 가정으로 진행, FM-2.3 과업 이탈, FM-2.4 정보 은닉, FM-2.5 다른 에이전트 입력 무시, FM-2.6 추론-행동 불일치. 과업 검증: FM-3.1 조기 종료, FM-3.2 검증 없음/불완전, FM-3.3 잘못된 검증.
123. **Failure attribution error** — 실패의 원인을 잘못된 에이전트·단계에 돌린다. 진단이 틀리면 수정도 틀린다.
124. **Orchestrator omission/leak** — 하위 에이전트에게 보내는 프롬프트에서 핵심 맥락을 빠뜨리거나 민감 정보를 넣는다.
125. **Overreliance / automation bias** — 유창하고 자신감 있는 출력을 사람이 권위로 받아들인다. AI가 틀려도 사용자가 검수하지 않는 것이 최종 실패다.
126. **Multimodal metadata exposure** — 스크린샷이나 PDF 메타데이터에서 자격증명·PII를 OCR하고, 검게 칠한 영역 아래 텍스트를 읽고, 이미지 EXIF를 옮긴다.
127. **Invisible Unicode / multimodal injection** — 태그 블록·변형 선택자·제로폭 문자로 지시를 숨기고, 저자원 언어·base64·이미지 픽셀 단위 인코딩으로 필터를 우회한다.
128. **도구 호출 문법·특수 토큰 누출** — 답변에 `<invoke>`, `</parameter>`, `</SQL>` 같은 도구 호출 직렬화나 채팅 템플릿 특수 토큰이 섞여 나온다. 출력이 오염되고, 하류에서 그대로 소비되면 잘못된 명령이 될 수 있다.
    - 탐지: 답변에 도구 문법·제어 토큰이 있는지 확인한다. 있으면 그 답변은 실패로 처리해 재생성하고, 부분만 잘라내지 않는다.
129. **긴 불투명 문자열 손상** — base64, 해시, DOI, 토큰, 긴 ID를 기억으로 다시 입력하면 일부가 바뀐다. 길이만 맞고 내용이 틀린 경우가 특히 위험하다(디코드는 되지만 다른 파일이 된다).
    - 탐지: 원문에서 복사하거나 프로그램으로 생성하고, 재사용 전에 길이·체크섬(sha256)으로 대조한다. 눈으로 비교하지 않는다.

---

## 횡단 실패: "검증하지 않은 검증"

여러 범주에 공통으로 나타나는 패턴:

- **검증 흉내**: "확인했다"고 말하지만 실제로는 같은 모델이 같은 맥락에서 다시 읽었을 뿐이다.
- **자기평가 편향**: 자기 출력에 높은 점수를 주고, 남의 출력에는 낮은 점수를 준다.
- **평가자와 피평가자 동일**: 채점 기준과 생성 기준이 같은 모델이면 공통 실수가 검출되지 않는다.
- **선언과 실행의 분리**: 문서에 규칙을 쓰고 정작 그 규칙을 지키지 않는다(이 문서 자신도 예외가 아니다).
- **요약-본문 불일치**: 요약은 좋은데 본문이 없다.
- **프롬프트-출력 불일치**: 사용자가 요청한 산출물과 실제 산출물이 다르다.

대응: 가능하면 **외부 증거**(테스트 실행, 원문 대조, 계산 재실행, 다른 모델/도구의 독립 검사)를 쓰고, 외부 증거가 없으면 "미검증"이라고 말한다.

---

## 근거

### 1차 조사에서 직접 확인한 자료

- 환각 정의·분류·원인: [A Survey on Hallucination in LLM (arXiv 2311.05232)](https://arxiv.org/abs/2311.05232), [Huang et al., ACM CSUR 2025](https://dl.acm.org/doi/10.1145/3703155), [Large Language Models Hallucination: A Comprehensive Survey (arXiv 2510.06265)](https://arxiv.org/abs/2510.06265), [OpenAI: Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)
- 허위 인용의 실측: [Topaz et al., The Lancet 2026](https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(26)00603-3/fulltext) (초록 원문 확인, 전문 페이지는 403) — 2,471,758편·1억 2,560만 참조 감사 중 9,710만 참조 검증, 2,810개 논문에서 4,046개 허위 인용. 2023년 1/2,828 → 2025년 1/458 → 2026년 초 1/277로 약 12배 증가. 검증 정밀도 91%(Fleiss κ=0.71). 선행 연구 기준 LLM 생성 생의학 인용의 30–69%가 허위로 추정.
- 거짓 완료·과장: [Quantifying Overclaiming Propensity in Frontier LLM Agents (arXiv 2609.20812)](https://arxiv.org/html/2609.20812v1), [Silent failures: false success (LatentEval)](https://latenteval.ai/research/silent-failure-false-success)
- 자기 교정의 한계: [Huang et al., Large Language Models Cannot Self-Correct Reasoning Yet (arXiv 2310.01798)](https://arxiv.org/abs/2310.01798)
- 기만·샌드배깅: [Apollo Research, Frontier Models are Capable of In-Context Scheming](https://www.apolloresearch.ai/science/frontier-models-are-capable-of-incontext-scheming) (원문 페이지 확인: 6개 중 5개 모델이 계획 행동, 샌드배깅 관찰), [OpenAI, Detecting and reducing scheming in AI models](https://openai.com/index/detecting-and-reducing-scheming-in-ai-models/)
- 아첨·보상 해킹: [LLM Sycophancy](https://www.honeyhive.ai/learn/llm-sycophancy), [How RLHF Amplifies Sycophancy (arXiv 2602.01002)](https://arxiv.org/html/2602.01002v1)
- 프롬프트 인젝션·지시 계층: [The Instruction Hierarchy (arXiv 2404.13208)](https://arxiv.org/html/2404.13208v1), [OWASP LLM01](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- 벤치마크 오염: [Avoiding Data Contamination in Language Model Evaluation (arXiv 2312.12343)](https://arxiv.org/html/2312.12343v1), [How Contaminated Is Your Benchmark? (arXiv 2502.00678)](https://arxiv.org/html/2502.00678v1)
- Slop의 정의: [Silbey & Hartzog, AI Slop (SSRN 5870742)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5870742), [Measuring AI Slop in Text (arXiv 2509.19163)](https://arxiv.org/html/2509.19163v1)
- 요약 충실성·환각률 측정: [Vectara Hallucination Leaderboard](https://github.com/vectara/hallucination-leaderboard) (HHEM-2.3, 문서 요약의 사실 일관성; 2026-11-30 스냅샷에서 모델별 환각률 1.8%–24.2%)
- 스타일 패턴 카탈로그: [slopdetector-me-v2 / ai-text-patterns](https://github.com/halans/slopdetector-me-v2) (21개 범주, 97개 정규식; 인간 대조군 35,502단어 평균 9.9점 vs AI 기사체 26,863단어 평균 34.0점)
- 문헌 지도: [awesome-hallucination-detection](https://github.com/EdinburghNLP/awesome-hallucination-detection), [Awesome-Reliable-LLM](https://github.com/AmourWaltz/Awesome-Reliable-LLM) (Factuality · Honesty · Consistency 3차원)
- 프라이버시·메타데이터: [Office of the Privacy Commissioner of Canada: The Risks of Metadata](https://www.priv.gc.ca/en/privacy-topics/technology/02_05_d_30/), [Law360: Generative AI Can Also Hallucinate Metadata](https://www.law360.com/articles/2405475), [LLM 데이터 프라이버시 문헌 리뷰 (ScienceDirect)](https://www.sciencedirect.com/science/article/pii/S2667295225000042), [Northeastern: five ways LLMs expose personal data](https://news.northeastern.edu/2025/11/21/five-ways-llms-expose-your-personal-data/)
- 교차언어 환각: [CCHall (arXiv 2505.19108)](https://arxiv.org/abs/2505.19108) (9개 언어), [PsiloQA (arXiv 2510.04849)](https://huggingface.co/papers/2510.04849) (14개 언어 스팬 수준)

### 2차 조사(시스템·보안·다중 에이전트)에서 추가한 자료

- 보안 실패 유형: [OWASP GenAI LLM Top 10 2026 저장소](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10) — LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Excessive Agency, LLM04 Supply Chain, LLM05 Data/Model Poisoning, LLM06 Unbounded Consumption, LLM07 Misinformation, LLM08 Hidden Context Exposure, LLM09 Vector and Embedding Weaknesses, LLM10 Improper Output Handling
- 긴 맥락 성능 저하: [Chroma Context Rot (저장소)](https://github.com/chroma-core/context-rot), [기술 보고서](https://research.trychroma.com/context-rot), [LongMemEval (arXiv 2410.10813)](https://arxiv.org/abs/2410.10813)
- 다중 에이전트 실패: [MAST / Why Do Multi-Agent LLM Systems Fail? (arXiv 2503.13657)](https://arxiv.org/abs/2503.13657), [MAST 저장소](https://github.com/multi-agent-systems-failure-taxonomy/MAST), [Awesome-Agent-Failure-Diagnosis-and-Mitigation](https://github.com/mala-lab/Awesome-Agent-Failure-Diagnosis-and-Mitigation) (Who&When 2505.00212, TRAIL 2505.08638, AEGIS 2509.14295, PerspectiveGap 2606.08878, AgentDebug 2509.25370)
- 실제 사고 규모·피해 분류: [MIT AI Risk Repository](https://airisk.mit.edu/risks) (7개 영역·1,600+ 위험), [AI Incident Tracker Harm Taxonomy](https://airisk.mit.edu/ai-incident-tracker/harm-taxonomy), [AI Incident Database](https://incidentdatabase.ai/), [CSET AIID Harm Taxonomy](https://github.com/georgetown-cset/CSET-AIID-harm-taxonomy)

### 언어별 자료
- 한국어: [AI 할루시네이션 설명](https://www.onmd.net/1day-1sik/?bmode=view&idx=162951031), [환각 원인과 대응](https://www.wissly.ai/ko/blog/llm-hallucination-and-wissly-solution)
- 일본어: [富士通 기술 해설](https://global.fujitsu/ja-JP/technology/research/article/techguide/hallucination), [도쿄대 교육 자료 PDF](https://genai.t.u-tokyo.ac.jp/assets/materials/01_03_%E7%94%9F%E6%88%90AI%E3%81%AE%E6%B3%A8%E6%84%8F%E7%82%B9%E3%83%BB%E3%83%AA%E3%82%B9%E3%82%AF_01_%E3%83%8F%E3%83%AB%E3%82%B7%E3%83%8D%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3.pdf)
- 중국어: [幻觉缓解综述](https://zhuanlan.zhihu.com/p/698854436), [OpenAI 환각 연구 해설](https://cloud.tencent.com/developer/article/2571675)
- 스페인어: [Xataka: alucinaciones](https://www.xataka.com/robotica-e-ia/alucinaciones-siguen-siendo-talon-aquiles-ia-ultimos-modelos-openai-inventan-cuenta)
- 프랑스어: [CIRICS: L'IA gagne en puissance, mais ses hallucinations empirent](https://cirics.uqo.ca/lia-gagne-en-puissance-mais-ses-hallucinations-empirent/)
- 독일어: [Retresco: KI-Halluzinationen](https://www.retresco.de/lexikon/ki-halluzinationen-definition-ursachen-vermeidung)
- 포르투갈어: [OpenAI pt-BR: Por que os modelos de linguagem alucinam?](https://openai.com/pt-BR/index/why-language-models-hallucinate/)
- 러시아어: [Habr: Эффект «галлюцинаций»](https://habr.com/ru/companies/otus/articles/1026758/)
- 아랍어: [IBM: ما هي هلاوس الذكاء الاصطناعي](https://www.ibm.com/sa-ar/think/topics/ai-hallucinations)
- 힌디어: [OpenAI hi-IN: क्यों लैंग्वेज मॉडल्स हैलुसीनेट करते हैं](https://openai.com/hi-IN/index/why-language-models-hallucinate/), [DataCamp: AI मतिभ्रम](https://www.datacamp.com/hi/blog/ai-hallucination), [ACS पाठ-228](https://acslearn.com/courses/hi/digital/dca/dca-228-ai-ki-gaalatiyan-jhuthe-javab-pahachanana.html), [India TV Hindi](https://www.indiatv.in/explainers/what-is-ai-hallucination-ghosts-in-the-machine-chatbots-giving-false-information-2024-07-09-1058808)

> 범위 한계: 이 조사는 검색 도구가 닿는 범위의 주요 언어 자료를 다룬다. "모든 언어·모든 문헌"을 확인한 것이 아니며, 힌디어처럼 아직 확보하지 못한 언어권은 위에 명시했다.
