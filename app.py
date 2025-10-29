import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="펜싱 부상 관리 시스템 (Streamlit)", layout="wide")

st.title("펜싱 부상 관리 시스템 – Streamlit 임베드")
st.caption("Canva가 생성한 HTML/CSS/JS를 Streamlit에서 그대로 실행")

# 옵션: 높이/스크롤 조정
height = st.sidebar.slider("임베드 높이(px)", 600, 1600, 1000, step=50)
scrolling = st.sidebar.checkbox("스크롤 허용", value=True)

html_path = Path(__file__).with_name("index.html")
if not html_path.exists():
    st.error("index.html 파일을 찾을 수 없습니다. 같은 폴더에 index.html을 넣어주세요.")
else:
    html = html_path.read_text(encoding="utf-8")
    # components.html 은 iframe 내에서 HTML/JS를 그대로 렌더링합니다.
    components.html(html, height=height, scrolling=scrolling)
    
st.markdown("""
---
#### 사용법
1) 같은 폴더의 `index.html`에 **Canva가 생성한 HTML**을 넣습니다. (Tailwind CDN, JS 모두 OK)  
2) 아래 명령으로 실행:  
```
pip install streamlit
streamlit run app.py
```
> 지오로케이션/카메라 등 브라우저 권한 기능은 `localhost`에서 정상 동작합니다. (HTTPS도 OK)
""")
