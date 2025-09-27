import streamlit as st
from PIL import Image
import numpy as np
from streamlit_image_coordinates import streamlit_image_coordinates

# --- 1. 頁面設定 (Page Configuration) ---
st.set_page_config(
    page_title="像素色彩畫廊",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- 2. 注入客製化 CSS (Inject Custom CSS) ---
css = """
@import url('https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400..700;1,400..700&family=Inter:wght@400;700&display=swap');

/* --- 整體與主題 --- */
body {
    color: #4F4F4F; /* 深灰色文字 */
    background-color: #FFF0F5; /* 薰衣草粉紅背景 */
}

/* --- 字體排印 --- */
h1, h2, h3, h4, h5, h6 {
    font-family: 'Lora', serif;
    font-weight: 600;
    color: #333333; /* 更深的標題顏色 */
}
body, div, label, button, span, p {
    font-family: 'Inter', sans-serif;
}

/* --- 佈局與容器 --- */
.stApp > header {
    background-color: transparent;
}
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    padding-left: 5rem;
    padding-right: 5rem;
}
[data-testid="stSidebar"] {
    background-color: #FFFFFF; /* 側邊欄改為白色 */
    border-right: 1px solid #E0E0E0;
}

/* --- 元件美化 --- */
/* 檔案上傳區域 */
[data-testid="stFileUploader"] {
    border: 2px dashed #D3D3D3;
    background-color: #FFFFF0; /* 乳白色 */
    border-radius: 10px;
    padding: 1rem;
}
[data-testid="stFileUploader"] label {
    font-family: 'Lora', serif;
    font-size: 1.2rem;
    color: #555555;
}

/* 圖片容器 */
.image-container {
    padding: 1rem;
    border-radius: 15px;
    background: rgba(255, 255, 255, 0.7);
    box-shadow: 0 8px 24px 0 rgba(0, 0, 0, 0.1);
    backdrop-filter: blur(4px);
    -webkit-backdrop-filter: blur(4px);
    border: 1px solid rgba(0, 0, 0, 0.08);
    cursor: crosshair;
}
.image-container img {
    border-radius: 10px;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

/* 色彩分析卡片 */
.color-info-card {
    background: rgba(255, 255, 255, 0.7);
    padding: 1.5rem;
    border-radius: 15px;
    box-shadow: 0 8px 24px 0 rgba(0, 0, 0, 0.1);
    border: 1px solid rgba(0, 0, 0, 0.08);
    transition: all 0.3s ease;
    height: 100%;
    position: relative; /* 為了花環定位 */
    overflow: visible; /* 允許花環顯示在邊框外 */
}

/* 花環效果 */
.color-info-card::before, .color-info-card::after {
    font-family: 'Lora', serif;
    font-size: 2.5rem;
    color: #DEB887; /* 淺棕色，更有復古感 */
    position: absolute;
    z-index: 1;
    opacity: 0.8;
}
.color-info-card::before {
    content: '❀';
    top: -20px;
    left: -15px;
    transform: rotate(-20deg);
}
.color-info-card::after {
    content: '🌿';
    bottom: -20px;
    right: -15px;
    transform: rotate(15deg);
}

.color-preview {
    width: 100%;
    height: 120px;
    border-radius: 10px;
    border: 2px solid #E0E0E0;
    box-shadow: inset 0 0 10px rgba(0,0,0,0.1);
    transition: background-color 0.5s ease;
}
"""
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


# --- 3. 應用程式狀態管理 (App State) ---
if 'coords' not in st.session_state:
    st.session_state.coords = None

# --- 4. 側邊欄 (Sidebar) ---
with st.sidebar:
    st.title("🌸")
    st.header("上傳畫作")
    uploaded_file = st.file_uploader(
        "選擇一張圖片檔案...",
        type=["png", "jpg", "jpeg", "bmp"],
        label_visibility="collapsed"
    )
    st.write("---")
    st.subheader("關於")
    st.info("這是一個色彩擷取工具，讓您探索影像中任一點的顏色。上傳您的作品，然後在主畫布上點擊，即可看到右側的色彩分析。")


# --- 5. 主頁面 (Main Page) ---
st.title("像素色彩畫廊")
st.write("--- ")

if uploaded_file is not None:
    pil_image = Image.open(uploaded_file).convert("RGB")
    image_array = np.array(pil_image)
    width, height = pil_image.size

    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown('<div class="image-container">', unsafe_allow_html=True)
        value = streamlit_image_coordinates(image_array, key="numpy")
        st.markdown('</div>', unsafe_allow_html=True)
        if value:
            st.session_state.coords = value['x'], value['y']

    with col2:
        st.markdown('<div class="color-info-card">', unsafe_allow_html=True)
        st.subheader("色彩分析")
        if st.session_state.coords:
            x, y = st.session_state.coords
            if 0 <= x < width and 0 <= y < height:
                r, g, b = pil_image.getpixel((x, y))
                color_hex = f"#{r:02x}{g:02x}{b:02x}"

                st.markdown(f'<div class="color-preview" style="background-color: {color_hex};"></div>', unsafe_allow_html=True)
                st.write("") # Spacer
                st.write(f"**HEX:** `{color_hex.upper()}`")
                # Create a new layout for RGB swatches and values
                st.markdown(f'''
                <div style="display: flex; justify-content: space-around; align-items: center; margin-top: 15px; margin-bottom: 10px;">
                    <!-- Red Channel -->
                    <div style="display: flex; flex-direction: column; align-items: center;">
                        <div title="Red: {r}" style="width: 40px; height: 40px; background-color: rgb({r}, 0, 0); border: 1px solid #D3D3D3; border-radius: 5px;"></div>
                        <code style="margin-top: 8px;">{r}</code>
                    </div>
                    <!-- Green Channel -->
                    <div style="display: flex; flex-direction: column; align-items: center;">
                        <div title="Green: {g}" style="width: 40px; height: 40px; background-color: rgb(0, {g}, 0); border: 1px solid #D3D3D3; border-radius: 5px;"></div>
                        <code style="margin-top: 8px;">{g}</code>
                    </div>
                    <!-- Blue Channel -->
                    <div style="display: flex; flex-direction: column; align-items: center;">
                        <div title="Blue: {b}" style="width: 40px; height: 40px; background-color: rgb(0, 0, {b}); border: 1px solid #D3D3D3; border-radius: 5px;"></div>
                        <code style="margin-top: 8px;">{b}</code>
                    </div>
                </div>
                ''', unsafe_allow_html=True)
                st.write(f"**座標:** `({x}, {y})`")
            else:
                st.info("請在左側圖片上點擊。")
        else:
            st.info("在左側的畫布上點擊，開始探索色彩。")
        st.markdown('</div>', unsafe_allow_html=True)

else:
    st.info("👈 請從左側側邊欄上傳您的畫作，開始一場色彩探索之旅。")
