from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ==============================================================================
# 1. CẤU HÌNH TRANG & BẢNG MÀU OKABE-ITO / COLORBLIND-SAFE
# ==============================================================================
st.set_page_config(
    page_title="Global Macro Dashboard",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded",
)

COLORS = {
    "primary": "#0072B2",       # Xanh dương đậm - Màu chính & Sidebar
    "primary_dark": "#005A8D",  # Xanh dương đậm hơn cho hover/active
    "highlight": "#D55E00",     # Cam đỏ đậm - Cảnh báo / Nhấn mạnh phụ (quốc gia nổi bật)
    "neutral": "#8C96A0",       # Xám xanh trung tính - Biến phụ / Dữ liệu nền
    "neutral_light": "#CBD5E1", # Xám nhạt - Đường phụ / Bar nền
    "bg_app": "#F4F6F9",        # Nền tổng thể sáng tối giản
    "card_bg": "#FFFFFF",       # Nền thẻ trắng
    "border": "#E2E8F0",        # Viền mảnh 1px
    "text": "#0F172A",          # Chữ chính
    "muted": "#475569",         # Chữ chú thích đậm rõ
}

QUARTILE_ORDER = [
    "Q1 (Thấp nhất)",
    "Q2 (Trung bình thấp)",
    "Q3 (Trung bình cao)",
    "Q4 (Cao nhất)",
    "Chưa phân nhóm (Khuyết GDP/người)",
]

BLUES_SEQ = {
    "Q1 (Thấp nhất)": "#9ECAE1",
    "Q2 (Trung bình thấp)": "#6BAED6",
    "Q3 (Trung bình cao)": "#3182BD",
    "Q4 (Cao nhất)": "#08519C",
    "Chưa phân nhóm (Khuyết GDP/người)": "#CBD5E1",
}
CHORO_SCALE = "Blues"

# Bảng ánh xạ ISO-2 (chữ hoa) -> ISO-3 chuẩn cho bản đồ Plotly Choropleth (theo quy ước TV1 & TV2)
ISO2_TO_ISO3 = {
    "AD": "AND", "AE": "ARE", "AF": "AFG", "AG": "ATG", "AL": "ALB", "AM": "ARM", "AO": "AGO", "AR": "ARG",
    "AS": "ASM", "AT": "AUT", "AU": "AUS", "AW": "ABW", "AZ": "AZE", "BA": "BIH", "BB": "BRB", "BD": "BGD",
    "BE": "BEL", "BF": "BFA", "BG": "BGR", "BH": "BHR", "BI": "BDI", "BJ": "BEN", "BM": "BMU", "BN": "BRN",
    "BO": "BOL", "BR": "BRA", "BS": "BHS", "BT": "BTN", "BW": "BWA", "BY": "BLR", "BZ": "BLZ", "CA": "CAN",
    "CD": "COD", "CF": "CAF", "CG": "COG", "CH": "CHE", "CI": "CIV", "CL": "CHL", "CM": "CMR", "CN": "CHN",
    "CO": "COL", "CR": "CRI", "CU": "CUB", "CV": "CPV", "CW": "CUW", "CY": "CYP", "CZ": "CZE", "DE": "DEU",
    "DJ": "DJI", "DK": "DNK", "DM": "DMA", "DO": "DOM", "DZ": "DZA", "EC": "ECU", "EE": "EST", "EG": "EGY",
    "ER": "ERI", "ES": "ESP", "ET": "ETH", "FI": "FIN", "FJ": "FJI", "FM": "FSM", "FO": "FRO", "FR": "FRA",
    "GA": "GAB", "GB": "GBR", "GD": "GRD", "GE": "GEO", "GH": "GHA", "GI": "GIB", "GL": "GRL", "GM": "GMB",
    "GN": "GIN", "GQ": "GNQ", "GR": "GRC", "GT": "GTM", "GU": "GUM", "GW": "GNB", "GY": "GUY", "HK": "HKG",
    "HN": "HND", "HR": "HRV", "HT": "HTI", "HU": "HUN", "ID": "IDN", "IE": "IRL", "IL": "ISR", "IM": "IMN",
    "IN": "IND", "IQ": "IRQ", "IR": "IRN", "IS": "ISL", "IT": "ITA", "JM": "JAM", "JO": "JOR", "JP": "JPN",
    "KE": "KEN", "KG": "KGZ", "KH": "KHM", "KI": "KIR", "KM": "COM", "KN": "KNA", "KP": "PRK", "KR": "KOR",
    "KW": "KWT", "KY": "CYM", "KZ": "KAZ", "LA": "LAO", "LB": "LBN", "LC": "LCA", "LI": "LIE", "LK": "LKA",
    "LR": "LBR", "LS": "LSO", "LT": "LTU", "LU": "LUX", "LV": "LVA", "LY": "LBY", "MA": "MAR", "MC": "MCO",
    "MD": "MDA", "ME": "MNE", "MF": "MAF", "MG": "MDG", "MH": "MHL", "MK": "MKD", "ML": "MLI", "MM": "MMR",
    "MN": "MNG", "MO": "MAC", "MP": "MNP", "MR": "MRT", "MT": "MLT", "MU": "MUS", "MV": "MDV", "MW": "MWI",
    "MX": "MEX", "MY": "MYS", "MZ": "MOZ", "NA": "NAM", "NC": "NCL", "NE": "NER", "NG": "NGA", "NI": "NIC",
    "NL": "NLD", "NO": "NOR", "NP": "NPL", "NR": "NRU", "NZ": "NZL", "OM": "OMN", "PA": "PAN", "PE": "PER",
    "PF": "PYF", "PG": "PNG", "PH": "PHL", "PK": "PAK", "PL": "POL", "PR": "PRI", "PS": "PSE", "PT": "PRT",
    "PW": "PLW", "PY": "PRY", "QA": "QAT", "RO": "ROU", "RS": "SRB", "RU": "RUS", "RW": "RWA", "SA": "SAU",
    "SB": "SLB", "SC": "SYC", "SD": "SDN", "SE": "SWE", "SG": "SGP", "SI": "SVN", "SK": "SVK", "SL": "SLE",
    "SM": "SMR", "SN": "SEN", "SO": "SOM", "SR": "SUR", "SS": "SSD", "ST": "STP", "SV": "SLV", "SX": "SXM",
    "SY": "SYR", "SZ": "SWZ", "TC": "TCA", "TD": "TCD", "TG": "TGO", "TH": "THA", "TJ": "TJK", "TL": "TLS",
    "TM": "TKM", "TN": "TUN", "TO": "TON", "TR": "TUR", "TT": "TTO", "TV": "TUV", "TW": "TWN", "TZ": "TZA",
    "UA": "UKR", "UG": "UGA", "US": "USA", "UY": "URY", "UZ": "UZB", "VC": "VCT", "VE": "VEN", "VG": "VGB",
    "VI": "VIR", "VN": "VNM", "VU": "VUT", "WS": "WSM", "XK": "XKX", "YE": "YEM", "ZA": "ZAF", "ZM": "ZMB",
    "ZW": "ZWE",
}


# ==============================================================================
# 2. CSS TỐI ƯU CỠ CHỮ CÂN ĐỐI & NÚT ĐIỀU HƯỚNG SIDEBAR CĂN THẲNG HÀNG TRÁI
# ==============================================================================
st.markdown(
    f"""
    <style>
    /* CỠ CHỮ CƠ SỞ CÂN ĐỐI 16PX */
    html, body, [class*="css"] {{
        font-size: 16px !important;
    }}
    .stApp {{
        background-color: {COLORS["bg_app"]};
        color: {COLORS["text"]};
    }}

    /* Căn chỉnh header & tối đa hóa không gian ngang */
    header[data-testid="stHeader"] {{
        background: transparent !important;
        height: 2.2rem !important;
    }}
    .block-container {{
        padding-top: 2.2rem !important;
        padding-bottom: 1.5rem !important;
        padding-left: 1.4rem !important;
        padding-right: 1.4rem !important;
        max-width: 100% !important;
    }}

    /* SIDEBAR TRÁI RỘNG RÃI (305PX) KHI MỞ & THU GỌN HOÀN TOÀN KHI ĐÓNG */
    section[data-testid="stSidebar"] {{
        background-color: {COLORS["primary"]};
        border-right: none;
    }}
    section[data-testid="stSidebar"][aria-expanded="true"] {{
        min-width: 300px !important;
        max-width: 315px !important;
        width: 305px !important;
    }}
    section[data-testid="stSidebar"][aria-expanded="false"] {{
        min-width: 0px !important;
        max-width: 0px !important;
        width: 0px !important;
        margin-left: 0px !important;
    }}
    section[data-testid="stSidebar"] > div:first-child {{
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }}
    section[data-testid="stSidebar"] * {{
        color: #FFFFFF !important;
    }}
    section[data-testid="stSidebar"] h2 {{
        font-size: 1.45rem !important;
        font-weight: 800 !important;
        margin-bottom: 2px !important;
    }}
    section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] small {{
        font-size: 0.92rem !important;
    }}
    section[data-testid="stSidebar"] hr {{
        border-color: rgba(255, 255, 255, 0.25) !important;
        margin: 0.8rem 0 !important;
    }}

    /* ÉP CĂN THẲNG LỀ TRÁI TUYỆT ĐỐI CHO TẤT CẢ NÚT TRONG SIDEBAR (GHI ĐÈ CENTER MẶC ĐỊNH CỦA STREAMLIT) */
    section[data-testid="stSidebar"] div[data-testid="stButton"] {{
        width: 100% !important;
    }}
    section[data-testid="stSidebar"] button {{
        width: 100% !important;
        display: flex !important;
        align-items: center !important;
        justify-content: flex-start !important;
        text-align: left !important;
        padding: 12px 14px !important;
        border-radius: 8px !important;
        border: none !important;
        border-left: 4px solid transparent !important;
        margin-bottom: 6px !important;
        transition: all 0.15s ease !important;
    }}
    section[data-testid="stSidebar"] button > div {{
        width: 100% !important;
        display: flex !important;
        justify-content: flex-start !important;
        text-align: left !important;
    }}
    section[data-testid="stSidebar"] button p {{
        font-size: 0.92rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.01em !important;
        line-height: 1.35 !important;
        color: #FFFFFF !important;
        margin: 0 !important;
        text-align: left !important;
        white-space: nowrap !important;
    }}
    /* Tab chưa chọn */
    section[data-testid="stSidebar"] button[kind="secondary"] {{
        background-color: transparent !important;
    }}
    section[data-testid="stSidebar"] button[kind="secondary"]:hover {{
        background-color: rgba(255, 255, 255, 0.14) !important;
    }}
    /* Tab đang chọn */
    section[data-testid="stSidebar"] button[kind="primary"] {{
        background-color: rgba(255, 255, 255, 0.24) !important;
        border-left: 4px solid #FFFFFF !important;
    }}
    section[data-testid="stSidebar"] button[kind="primary"] p {{
        font-weight: 800 !important;
    }}

   /* ĐỒNG BỘ MÀU TƯƠNG TÁC SANG XANH #0072B2 (GHI ĐÈ MÀU ĐỎ MẶC ĐỊNH CỦA STREAMLIT/BASEWEB) */
    :root {{
        --primary-color: {COLORS["primary"]} !important;
    }}

    /* 1. Tag quốc gia được chọn trong Multiselect */
    span[data-baseweb="tag"] {{
        background-color: {COLORS["primary"]} !important;
        color: #FFFFFF !important;
        border-radius: 6px !important;
    }}
    span[data-baseweb="tag"] span,
    span[data-baseweb="tag"] svg {{
        color: #FFFFFF !important;
        fill: #FFFFFF !important;
    }}

    /* 2. Thanh trượt Slider (nút tròn, đoạn thanh active và số năm) */
    div[data-testid="stSlider"] div[role="slider"] {{
        background-color: {COLORS["primary"]} !important;
        border-color: {COLORS["primary"]} !important;
        box-shadow: none !important;
    }}
    div[data-testid="stSlider"] div[data-baseweb="slider"] > div > div > div {{
        background-color: {COLORS["primary"]} !important;
    }}
    div[data-testid="stSlider"] div[data-testid="stThumbValue"],
    div[data-testid="stSliderTickBarMin"],
    div[data-testid="stSliderTickBarMax"] {{
        color: {COLORS["primary"]} !important;
        font-weight: 700 !important;
    }}

    /* 3. Viền focus khi click vào ô Selectbox / Multiselect / NumberInput */
    div[data-baseweb="select"] > div:focus-within,
    div[data-baseweb="input"] > div:focus-within {{
        border-color: {COLORS["primary"]} !important;
        box-shadow: 0 0 0 1px {COLORS["primary"]} !important;
    }}
    input[type="checkbox"], input[type="radio"] {{
        accent-color: {COLORS["primary"]} !important;
    }}
    
    /* NHÃN WIDGET, INPUT, POPOVER, SLIDER (KHÔNG BỊ CẮT CHỮ "...") */
    label[data-testid="stWidgetLabel"] p {{
        font-size: 0.94rem !important;
        font-weight: 600 !important;
        color: {COLORS["text"]} !important;
        white-space: nowrap !important;
    }}
    .filter-col-label {{
        font-size: 0.94rem;
        font-weight: 600;
        color: {COLORS["text"]};
        margin-bottom: 5px;
        white-space: nowrap;
    }}
    div[data-testid="stPopover"] > button {{
        border: 1px solid #CBD5E1 !important;
        background-color: #F8FAFC !important;
        color: {COLORS["text"]} !important;
        border-radius: 8px !important;
        padding: 0.45rem 0.75rem !important;
        font-size: 0.92rem !important;
        font-weight: 600 !important;
        justify-content: space-between !important;
    }}
    div[data-testid="stPopover"] > button:hover {{
        border-color: {COLORS["primary"]} !important;
        background-color: #EBF5FB !important;
    }}
    div[data-testid="stPopoverBody"] label p {{
        font-size: 0.95rem !important;
    }}
    div[data-baseweb="select"] * {{
        font-size: 0.93rem !important;
    }}
    div[data-testid="stNumberInput"] input {{
        font-size: 0.95rem !important;
    }}
    div[data-testid="stSlider"] div[data-testid="stTickBarMin"],
    div[data-testid="stSlider"] div[data-testid="stTickBarMax"],
    div[data-testid="stThumbValue"] {{
        font-size: 0.88rem !important;
    }}

    /* NÚT ĐẶT LẠI BỘ LỌC NẰM GÓC TRÊN PHẢI KHỐI FILTERS (CHỈ ÁP DỤNG VÙNG MAIN) */
    section[data-testid="stMain"] button[kind="secondary"] {{
        border: 1px solid #CBD5E1 !important;
        background-color: #F8FAFC !important;
        color: {COLORS["primary_dark"]} !important;
        border-radius: 8px !important;
        font-size: 0.9rem !important;
        font-weight: 600 !important;
        padding: 0.35rem 0.7rem !important;
        white-space: nowrap !important;
    }}
    section[data-testid="stMain"] button[kind="secondary"]:hover {{
        border-color: {COLORS["primary"]} !important;
        background-color: #EBF5FB !important;
    }}

    /* TIÊU ĐỀ BỘ LỌC */
    .top-filter-header {{
        font-size: 1rem !important;
        font-weight: 700 !important;
        color: #0F172A !important;
        border-left: 4px solid {COLORS["primary"]};
        padding-left: 10px;
        padding-top: 2px;
        padding-bottom: 2px;
    }}
    div[data-baseweb="select"] > div,
    div[data-testid="stNumberInput"] > div {{
        background-color: #F8FAFC !important;
        border-color: #CBD5E1 !important;
        border-radius: 8px !important;
    }}

   /* HÀNG 2: 4 THẺ KPI DÀN NGANG (3 DÒNG CĂN TRÁI: TIÊU ĐỀ -> CON SỐ -> DÒNG PHỤ) */
    .kpi-horizontal-card {{
        background-color: {COLORS["card_bg"]};
        border: 1px solid {COLORS["border"]};
        border-radius: 10px;
        padding: 14px 16px;
        display: flex;
        flex-direction: column;
        align-items: flex-start;
        justify-content: center;
        text-align: left;
        margin-bottom: 12px;
        min-height: 128px;
    }}
    .kpi-sub-label {{
        font-size: 0.9rem;
        font-weight: 600;
        color: {COLORS["muted"]};
        margin-bottom: 6px;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        width: 100%;
    }}
    .kpi-big-num {{
        font-size: 1.85rem;
        font-weight: 800;
        color: {COLORS["text"]};
        line-height: 1.15;
        margin-bottom: 6px;
        white-space: nowrap;
    }}
    .kpi-sub-detail {{
        font-size: 0.82rem;
        color: {COLORS["muted"]};
        line-height: 1.4;
        white-space: normal;
        width: 100%;
    }}

    /* CARD BIỂU ĐỒ DÀN NGANG RỘNG & TIÊU ĐỀ BIỂU ĐỒ */
    div[data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: #FFFFFF !important;
        border: 1px solid {COLORS["border"]} !important;
        border-radius: 10px !important;
        box-shadow: none !important;
        padding: 12px 15px !important;
    }}
    div[data-testid="stVerticalBlockBorderWrapper"] p strong {{
        font-size: 1.05rem !important;
    }}
    div[data-testid="stDataFrame"] * {{
        font-size: 0.92rem !important;
    }}
    .method-note-box {{
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #0072B2;
        border-radius: 8px;
        padding: 10px 14px;
        font-size: 0.86rem;
        color: #334155;
        margin-top: 8px;
        line-height: 1.45;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# 3. HÀM CHUẨN HÓA DATA-INK RATIO & THỐNG KÊ TƯƠNG QUAN
# ==============================================================================
def apply_tufte_style(fig: go.Figure, height: int = 300, show_legend: bool = True) -> go.Figure:
    fig.update_layout(
        height=height,
        margin=dict(l=10, r=14, t=16, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=COLORS["text"], size=13.5),
        showlegend=show_legend,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            title=None,
            font=dict(size=13, color=COLORS["muted"]),
        ),
    )
    fig.update_xaxes(
        showline=True,
        linewidth=1,
        linecolor="#CBD5E1",
        mirror=False,
        showgrid=False,
        zeroline=False,
        tickfont=dict(color=COLORS["muted"], size=12.5),
        title_font=dict(color=COLORS["text"], size=13.5),
    )
    fig.update_yaxes(
        showline=False,
        mirror=False,
        showgrid=True,
        gridwidth=1,
        gridcolor="rgba(140, 150, 160, 0.18)",
        zeroline=False,
        tickfont=dict(color=COLORS["muted"], size=12.5),
        title_font=dict(color=COLORS["text"], size=13.5),
    )
    return fig


def render_kpi_card(value: str, title: str, detail: str, is_warn: bool = False):
    warn_cls = " warn" if is_warn else ""
    num_color = COLORS["primary"]
    st.markdown(
        f"""
        <div class="kpi-horizontal-card{warn_cls}" style="align-items: center; justify-content: center; text-align: center; min-height: 128px;">
            <div class="kpi-sub-label" style="text-align: center;">{title}</div>
            <div class="kpi-big-num" style="text-align: center; color: {num_color};">{value}</div>
            <div class="kpi-sub-detail" style="text-align: center; white-space: normal; line-height: 1.4;">{detail}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

def compute_corr_metrics(x: pd.Series, y: pd.Series) -> tuple[float, float]:
    if len(x) < 2:
        return np.nan, np.nan
    r = float(x.corr(y, method="pearson"))
    rho = float(x.corr(y, method="spearman"))
    return r, rho


@st.cache_data(show_spinner=False)
def build_choropleth_fig(df_map_sub: pd.DataFrame, map_var: str) -> go.Figure:
    fig_choro = px.choropleth(
        df_map_sub,
        locations="Mã ISO",
        color=map_var,
        hover_name="Quốc gia",
        hover_data={"Nhóm thu nhập": True, "iso2_upper": True, "Mã ISO": True, map_var: ":.2f"},
        color_continuous_scale=CHORO_SCALE,
    )
    fig_choro.update_geos(
        resolution=110,
        showframe=False,
        showcoastlines=True,
        coastlinecolor="#CBD5E1",
        showocean=False,
        showlakes=False,
        projection_type="equirectangular",
    )
    fig_choro.update_layout(
        height=495,
        margin=dict(l=0, r=0, t=8, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(size=13.5),
    )
    return fig_choro


# ==============================================================================
# 4. NẠP DỮ LIỆU CHUẨN BÀN GIAO TỪ TV1, TV2, TV3, TV4
# ==============================================================================
@st.cache_data(show_spinner=False)
def resolve_project_root() -> str:
    here = Path(__file__).resolve().parent
    candidates = [
        here,
        here.parent,
        Path.cwd(),
        Path.cwd() / "World_bank_Macro_Dashboard",
        Path.cwd() / "World_bank_Macro_Dashboard",
        here / "extracted_wb" / "World_bank_Macro_Dashboard",
    ]
    for base in candidates:
        if (base / "data" / "processed" / "world_bank_2010_2023.csv").is_file():
            return str(base)
    return str(here.parent if (here.name == "app") else here)


PROJECT_ROOT = resolve_project_root()


@st.cache_data(show_spinner=False)
def load_real_macro_data(root_dir: str) -> pd.DataFrame:
    base = Path(root_dir)
    csv_path = base / "data" / "processed" / "world_bank_2010_2023.csv"
    if not csv_path.is_file():
        st.error(f"Không tìm thấy tệp dữ liệu chuẩn tại: `{csv_path}`. Vui lòng đặt file dashboard vào thư mục `app/` của dự án `World_bank_Macro_Dashboard-final`.")
        st.stop()

    # Đọc giữ nguyên 'na' của Namibia theo quy ước TV1
    df = pd.read_csv(csv_path, keep_default_na=True, na_values=[""])
    df["country_id"] = df["country_id"].astype(str).str.strip().str.lower()
    df["iso2_upper"] = df["country_id"].str.upper()
    df["Mã ISO"] = df["iso2_upper"].map(ISO2_TO_ISO3).fillna(df["iso2_upper"])

    # Chuẩn hóa tên cột tiếng Việt hiển thị trên UI (giữ nguyên 100% giá trị gốc từ TV1)
    df = df.rename(
        columns={
            "country_name": "Quốc gia",
            "year": "Năm",
            "GDP Growth (% Annual)": "Tăng trưởng GDP (%)",
            "Inflation (CPI %)": "Lạm phát CPI (%)",
            "Unemployment Rate (%)": "Tỷ lệ thất nghiệp (%)",
            "GDP per Capita (Current USD)": "GDP bình quân (USD)",
        }
    )

    # Phân nhóm Tứ phân vị log10(GDP per Capita) đúng chuẩn TV3 (rq3_quartile_spread.csv)
    pos_gdp = df["GDP bình quân (USD)"].where(df["GDP bình quân (USD)"] > 0)
    df["log10_GDP_per_Capita"] = np.log10(pos_gdp)
    df["Nhóm thu nhập"] = pd.qcut(
        df["log10_GDP_per_Capita"],
        q=4,
        labels=[
            "Q1 (Thấp nhất)",
            "Q2 (Trung bình thấp)",
            "Q3 (Trung bình cao)",
            "Q4 (Cao nhất)",
        ],
    ).astype(object)
    df["Nhóm thu nhập"] = df["Nhóm thu nhập"].fillna("Chưa phân nhóm (Khuyết GDP/người)")

    # Gắn nhãn giai đoạn (period_comparison.csv)
    df["Giai đoạn"] = np.select(
        [df["Năm"] <= 2014, df["Năm"] <= 2019],
        ["2010-2014", "2015-2019"],
        default="2020-2023",
    )
    return df


@st.cache_data(show_spinner=False)
def load_handover_tables(root_dir: str) -> dict[str, pd.DataFrame]:
    tables_dir = Path(root_dir) / "outputs" / "tables"
    table_names = [
        "dashboard_benchmark_summary.csv",
        "dashboard_pair_benchmark.csv",
        "correlation_pair_details.csv",
        "correlation_sensitivity.csv",
        "rq3_quartile_spread.csv",
        "panel_scope_comparison.csv",
        "period_comparison.csv",
        "period_change.csv",
        "data_quality_summary.csv",
        "missingness_by_year.csv",
        "spatial_matching_report.csv",
        "country_id_check_for_TV2.csv",
        "acceptance_criteria.csv",
    ]
    loaded = {}
    for name in table_names:
        p = tables_dir / name
        if p.is_file():
            loaded[name] = pd.read_csv(p, keep_default_na=True, na_values=[""])
    return loaded


df_raw = load_real_macro_data(PROJECT_ROOT)
handover_tables = load_handover_tables(PROJECT_ROOT)

all_incomes = [
    q for q in QUARTILE_ORDER if q in set(df_raw["Nhóm thu nhập"].unique())
]
all_countries = sorted(df_raw["Quốc gia"].unique())
min_yr, max_yr = int(df_raw["Năm"].min()), int(df_raw["Năm"].max())
default_highlight = "Viet Nam" if "Viet Nam" in all_countries else all_countries[0]

for inc in all_incomes:
    if f"inc_{inc}" not in st.session_state:
        st.session_state[f"inc_{inc}"] = True

if "f_countries" not in st.session_state:
    st.session_state.f_countries = []
if "f_years" not in st.session_state:
    st.session_state.f_years = (min_yr, max_yr)
if "f_highlight" not in st.session_state:
    st.session_state.f_highlight = default_highlight
if "f_top_n" not in st.session_state:
    st.session_state.f_top_n = 10

PERIOD_PRESETS = {
    "Toàn giai đoạn (2010–2023)": (2010, 2023),
    "Giai đoạn 1 (2010–2014)": (2010, 2014),
    "Giai đoạn 2 (2015–2019)": (2015, 2019),
    "Giai đoạn 3 (2020–2023)": (2020, 2023),
}


def set_year_range(yr_tuple):
    st.session_state.f_years = yr_tuple


def render_year_popover():
    y0, y1 = st.session_state.f_years
    lbl = f"{y0} – {y1}" if y0 != y1 else f"Năm {y0}"
    with st.popover(lbl, use_container_width=True):
        st.caption("Chọn nhanh theo chu kỳ nghiên cứu:")
        for p_name, p_range in PERIOD_PRESETS.items():
            clamped = (max(min_yr, p_range[0]), min(max_yr, p_range[1]))
            is_active = (y0, y1) == clamped
            st.button(
                f"✓ {p_name}" if is_active else p_name,
                key=f"btn_yr_{p_range[0]}_{p_range[1]}",
                on_click=set_year_range,
                args=(clamped,),
                type="primary" if is_active else "secondary",
                use_container_width=True,
            )
        st.markdown("---")
        st.slider(
            "Hoặc kéo chọn khoảng năm tùy chỉnh",
            min_value=min_yr,
            max_value=max_yr,
            key="f_years",
        )


def set_all_incomes(val: bool):
    for inc in all_incomes:
        st.session_state[f"inc_{inc}"] = val


def reset_filters():
    set_all_incomes(True)
    st.session_state.f_countries = []
    st.session_state.f_years = (min_yr, max_yr)
    st.session_state.f_highlight = default_highlight
    st.session_state.f_top_n = 10


# ==============================================================================
# 5. VÙNG TRÁI: SIDEBAR XANH DƯƠNG GỌN SẠCH — 4 NÚT TAB ĐIỀU HƯỚNG CĂN THẲNG LỀ TRÁI
# ==============================================================================
NAV_TABS = [
    "XU HƯỚNG & TĂNG TRƯỞNG",
    "THẤT NGHIỆP & THU NHẬP",
    "CHẤT LƯỢNG DỮ LIỆU",
    "BẢN ĐỒ KHÔNG GIAN",
]

if "active_idx" not in st.session_state:
    st.session_state.active_idx = 1

with st.sidebar:
    st.markdown("## 🌐 WB MACRO")
    st.caption("Growth · Inflation · Labor")
    st.markdown("---")
    for idx, tab_label in enumerate(NAV_TABS, start=1):
        btn_type = "primary" if st.session_state.active_idx == idx else "secondary"
        if st.button(tab_label, key=f"nav_btn_{idx}", use_container_width=True, type=btn_type):
            st.session_state.active_idx = idx
            st.rerun()

active_idx = st.session_state.active_idx


# ==============================================================================
# 6. THANH BREADCRUMB (TÊN DASHBOARD / TÊN TAB) + MỐC DỮ LIỆU BÊN PHẢI
# ==============================================================================
TAB_DISPLAY_NAMES = {
    1: "Xu hướng & Tăng trưởng (US1)",
    2: "Thất nghiệp & Thu nhập (US2)",
    3: "Chất lượng dữ liệu",
    4: "Bản đồ không gian",
}
current_tab_title = TAB_DISPLAY_NAMES.get(active_idx, "")

st.markdown(
    f"""
    <div style="
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 4px 2px 12px 2px;
        margin-bottom: 14px;
        border-bottom: 1px solid #E2E8F0;
        flex-wrap: wrap;
        gap: 10px;
    ">
        <div style="display: flex; align-items: center; gap: 10px; font-size: 0.98rem;">
            <span style="color: #64748B; font-weight: 500;">WB Macro</span>
            <span style="color: #CBD5E1; font-weight: 400;">/</span>
            <span style="color: #0F172A; font-weight: 700;">{current_tab_title}</span>
        </div>
        <div style="color: #64748B; font-size: 0.92rem; font-weight: 500;">
           🌐 World Bank (WDI) · 2010 – 2023
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


def render_income_popover():
    cur_incs = [inc for inc in all_incomes if st.session_state[f"inc_{inc}"]]
    if len(cur_incs) == len(all_incomes):
        lbl = "Tất cả (Q1–Q4 & Khuyết)"
    else:
        short_names = [i.split(" ")[0] if i.startswith("Q") else "Khuyết" for i in cur_incs]
        lbl = f"{', '.join(short_names) if short_names else 'Chưa chọn'}"
    with st.popover(lbl, use_container_width=True):
        b1, b2 = st.columns(2)
        with b1:
            st.button("Chọn tất cả", key="btn_inc_all", on_click=set_all_incomes, args=(True,), use_container_width=True)
        with b2:
            st.button("Bỏ chọn hết", key="btn_inc_none", on_click=set_all_incomes, args=(False,), use_container_width=True)
        st.markdown("---")
        for inc in all_incomes:
            st.checkbox(inc, key=f"inc_{inc}")


with st.container(border=True):
    hdr_left, hdr_right = st.columns([4.2, 1.3])
    with hdr_left:
        if active_idx == 1:
            st.markdown('<div class="top-filter-header">Phạm vi dữ liệu xu hướng & tăng trưởng</div>', unsafe_allow_html=True)
        elif active_idx == 2:
            st.markdown('<div class="top-filter-header">Phạm vi dữ liệu thất nghiệp & thu nhập</div>', unsafe_allow_html=True)
        elif active_idx == 3:
            st.markdown('<div class="top-filter-header">Phạm vi đánh giá chất lượng dữ liệu</div>', unsafe_allow_html=True)
        elif active_idx == 4:
            st.markdown('<div class="top-filter-header">Phạm vi hiển thị trên bản đồ</div>', unsafe_allow_html=True)
    with hdr_right:
        st.button("↺ Đặt lại bộ lọc", on_click=reset_filters, use_container_width=True)

    if active_idx in [1, 2]:
        fc1, fc2, fc3, fc4, fc5 = st.columns([1.15, 1.25, 1.05, 1.05, 1.15])
        with fc1:
            st.multiselect(
                "Quốc gia",
                options=all_countries,
                key="f_countries",
                placeholder="Tất cả 217 quốc gia...",
            )
        with fc2:
            st.markdown('<div class="filter-col-label">Nhóm thu nhập GDP/người</div>', unsafe_allow_html=True)
            render_income_popover()
        with fc3:
            st.markdown('<div class="filter-col-label">Giai đoạn năm</div>', unsafe_allow_html=True)
            render_year_popover()
        with fc4:
            st.selectbox("Quốc gia nổi bật", options=all_countries, key="f_highlight")
        with fc5:
            st.number_input("Số lượng xếp hạng", min_value=5, max_value=20, key="f_top_n")

    elif active_idx == 3:
        fc1, fc2, fc3 = st.columns([1.4, 1.3, 1.3])
        with fc1:
            st.multiselect(
                "Quốc gia",
                options=all_countries,
                key="f_countries",
                placeholder="Tất cả 217 quốc gia...",
            )
        with fc2:
            st.markdown('<div class="filter-col-label">Nhóm thu nhập GDP/người</div>', unsafe_allow_html=True)
            render_income_popover()
        with fc3:
            st.markdown('<div class="filter-col-label">Giai đoạn năm</div>', unsafe_allow_html=True)
            render_year_popover()

    elif active_idx == 4:
        fc1, fc2, fc3 = st.columns([1.4, 1.3, 1.3])
        with fc1:
            st.multiselect(
                "Quốc gia",
                options=all_countries,
                key="f_countries",
                placeholder="Tất cả 217 quốc gia...",
            )
        with fc2:
            st.markdown('<div class="filter-col-label">Nhóm thu nhập GDP/người</div>', unsafe_allow_html=True)
            render_income_popover()
        with fc3:
            st.selectbox("Quốc gia nổi bật", options=all_countries, key="f_highlight")

# Đọc giá trị hiện hành từ session_state
sel_countries = st.session_state.f_countries
sel_incomes = [inc for inc in all_incomes if st.session_state[f"inc_{inc}"]]
sel_years = st.session_state.f_years
sel_highlight = st.session_state.f_highlight
sel_top_n = st.session_state.f_top_n

# Lọc dữ liệu an toàn
df_base = df_raw[df_raw["Nhóm thu nhập"].isin(sel_incomes)]
if sel_countries:
    df_base = df_base[df_base["Quốc gia"].isin(sel_countries)]

if df_base.empty:
    st.warning("Tập dữ liệu lọc đang rỗng (không có quan sát hợp lệ). Vui lòng mở bộ lọc phía trên và chọn lại hoặc nhấn **Đặt lại bộ lọc**.")
    st.stop()

df_period = df_base[(df_base["Năm"] >= sel_years[0]) & (df_base["Năm"] <= sel_years[1])]
if df_period.empty:
    st.warning("Không có dữ liệu trong khoảng năm đã chọn. Vui lòng điều chỉnh thanh trượt năm.")
    st.stop()

latest_yr = int(df_period["Năm"].max())
df_latest = df_period[df_period["Năm"] == latest_yr]


# ==============================================================================
# 7. HÀNG 2 (4 THẺ KPI DÀN NGANG) + HÀNG 3 & 4 (BIỂU ĐỒ DÀN NGANG RỘNG)
# ==============================================================================

# ------------------------------------------------------------------------------
# TAB 1: XU HƯỚNG & TĂNG TRƯỞNG – LẠM PHÁT (USER STORY 1 · RQ1, RQ2, RQ4)
# ------------------------------------------------------------------------------
@st.fragment
def render_tab_1():
    valid_g_s = df_latest["Tăng trưởng GDP (%)"].dropna()
    valid_i_s = df_latest["Lạm phát CPI (%)"].dropna()

    med_g = float(valid_g_s.median()) if len(valid_g_s) > 0 else np.nan
    q25_g, q75_g = (valid_g_s.quantile([0.25, 0.75]).values if len(valid_g_s) > 0 else (np.nan, np.nan))
    med_i = float(valid_i_s.median()) if len(valid_i_s) > 0 else np.nan
    q25_i, q75_i = (valid_i_s.quantile([0.25, 0.75]).values if len(valid_i_s) > 0 else (np.nan, np.nan))

    hl_row = df_latest[df_latest["Quốc gia"] == sel_highlight]
    hl_g = hl_row["Tăng trưởng GDP (%)"].values[0] if (not hl_row.empty and pd.notna(hl_row["Tăng trưởng GDP (%)"].values[0])) else np.nan
    hl_i = hl_row["Lạm phát CPI (%)"].values[0] if (not hl_row.empty and pd.notna(hl_row["Lạm phát CPI (%)"].values[0])) else np.nan

    pos_growth_pct = int(round((valid_g_s > 0).mean() * 100)) if len(valid_g_s) > 0 else 0

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card(
            f"{med_g:+.2f}%" if pd.notna(med_g) else "N/A",
            f"Trung vị GDP",
            f"{sel_highlight}: <b style='color:{COLORS['highlight']};'>{f'{hl_g:+.2f}%' if pd.notna(hl_g) else 'Khuyết'}</b><br>IQR [{q25_g:.1f}%, {q75_g:.1f}%]" if pd.notna(med_g) else "Không có dữ liệu",
        )
    with k2:
        render_kpi_card(
            f"{med_i:.2f}%" if pd.notna(med_i) else "N/A",
            f"Trung vị CPI",
            f"{sel_highlight}: <b style='color:{COLORS['highlight']};'>{f'{hl_i:.2f}%' if pd.notna(hl_i) else 'Khuyết'}</b><br>IQR [{q25_i:.1f}%, {q75_i:.1f}%]" if pd.notna(med_i) else "Không có dữ liệu",
            is_warn=True,
        )
    with k3:
        render_kpi_card(
            f"{pos_growth_pct}%",
            "Tỷ lệ tăng trưởng dương",
            f"<b>{int((valid_g_s > 0).sum())}/{len(valid_g_s)}</b> quốc gia ({latest_yr})",
        )
    with k4:
        render_kpi_card(
            f"{len(valid_g_s)} / {len(df_latest)}",
            f"Độ phủ dữ liệu",
            f"Trên tổng số <b>{df_period['Quốc gia'].nunique()}</b> quốc gia",
        )

    r1_left, r1_right = st.columns([1.25, 1.05])
    with r1_left:
        with st.container(border=True):
            tc1, tc2 = st.columns([2.1, 1.0])
            with tc1:
                st.markdown(f"**1. Xu hướng chuỗi thời gian ({sel_years[0]}–{sel_years[1]})**")
            with tc2:
                ts_var = st.selectbox(
                    "Chỉ số xu hướng",
                    ["Tăng trưởng GDP (%)", "Lạm phát CPI (%)"],
                    label_visibility="collapsed",
                    key="us1_ts_var",
                )

            agg_ts = (
                df_period.groupby("Năm")[ts_var]
                .agg(
                    median="median",
                    q25=lambda s: s.quantile(0.25),
                    q75=lambda s: s.quantile(0.75),
                    n_valid="count",
                )
                .reset_index()
            )
            hl_ts = df_period[df_period["Quốc gia"] == sel_highlight].sort_values("Năm")

            fig_area = go.Figure()
            fig_area.add_trace(
                go.Scatter(
                    x=pd.concat([agg_ts["Năm"], agg_ts["Năm"][::-1]]),
                    y=pd.concat([agg_ts["q75"], agg_ts["q25"][::-1]]),
                    fill="toself",
                    fillcolor="rgba(0, 114, 178, 0.14)",
                    line=dict(color="rgba(255,255,255,0)"),
                    name="Dải Q25–Q75",
                    hoverinfo="skip",
                )
            )
            fig_area.add_trace(
                go.Scatter(
                    x=agg_ts["Năm"],
                    y=agg_ts["median"],
                    mode="lines+markers",
                    name="Trung vị toàn mẫu lọc",
                    customdata=agg_ts["n_valid"],
                    hovertemplate="Năm %{x}<br>Trung vị: %{y:.2f}%<br>Số QG hợp lệ (N): %{customdata}<extra></extra>",
                    line=dict(color=COLORS["primary"], width=2.8),
                    marker=dict(size=6),
                )
            )
            if not hl_ts.empty and hl_ts[ts_var].notna().any():
                fig_area.add_trace(
                    go.Scatter(
                        x=hl_ts["Năm"],
                        y=hl_ts[ts_var],
                        mode="lines+markers",
                        name=f"{sel_highlight}",
                        hovertemplate=f"{sel_highlight} (%{{x}}): %{{y:.2f}}%<extra></extra>",
                        line=dict(color=COLORS["highlight"], width=2.4, dash="dash"),
                        marker=dict(size=6),
                    )
                )
            fig_area = apply_tufte_style(fig_area, height=300)
            st.plotly_chart(fig_area, use_container_width=True)

    with r1_right:
        with st.container(border=True):
            sc_h1, sc_h2, sc_h3 = st.columns([1.6, 1.0, 0.9])
            with sc_h1:
                st.markdown("**2. Tương quan tăng trưởng - Lạm phát**")
            with sc_h2:
                rq2_scope = st.selectbox(
                    "Phạm vi RQ2",
                    [f"Năm {latest_yr}", f"Giai đoạn {sel_years[0]}–{sel_years[1]}"],
                    label_visibility="collapsed",
                    key="rq2_scope",
                )
            with sc_h3:
                zoom_p1_99 = st.checkbox(
                    "Ẩn điểm cực trị",
                    value=True,
                    key="rq2_zoom",
                    help="Phóng to vùng 98% dữ liệu phổ biến (giữa phân vị 1% và 99%) để dễ quan sát, không làm thay đổi hệ số tương quan gốc.",
                )
            sc_base = df_latest if rq2_scope.startswith("Năm") else df_period
            n_total_scope = len(sc_base)
            sc_df = sc_base.dropna(subset=["Tăng trưởng GDP (%)", "Lạm phát CPI (%)"]).copy()
            n_pair_rq2 = len(sc_df)
            n_miss_rq2 = n_total_scope - n_pair_rq2
            r_rq2, rho_rq2 = compute_corr_metrics(sc_df["Tăng trưởng GDP (%)"], sc_df["Lạm phát CPI (%)"])

            st.caption(
                f"N hợp lệ = **{n_pair_rq2:,}** (loại {n_miss_rq2:,} dòng thiếu) · "
                f"Pearson r = **{r_rq2:+.3f}** · Spearman ρ = **{rho_rq2:+.3f}**"
                if pd.notna(r_rq2) else "Không đủ cặp quan sát hợp lệ"
            )

            sc_plot = sc_df.copy()
            if zoom_p1_99 and len(sc_plot) >= 10:
                x_lo, x_hi = sc_plot["Tăng trưởng GDP (%)"].quantile([0.01, 0.99])
                y_lo, y_hi = sc_plot["Lạm phát CPI (%)"].quantile([0.01, 0.99])
                sc_plot = sc_plot[
                    sc_plot["Tăng trưởng GDP (%)"].between(x_lo, x_hi)
                    & sc_plot["Lạm phát CPI (%)"].between(y_lo, y_hi)
                ]

            fig_sc = px.scatter(
                sc_plot,
                x="Tăng trưởng GDP (%)",
                y="Lạm phát CPI (%)",
                color="Nhóm thu nhập",
                hover_name="Quốc gia",
                hover_data={"Năm": True, "Tăng trưởng GDP (%)": ":.2f", "Lạm phát CPI (%)": ":.2f"},
                color_discrete_map=BLUES_SEQ,
                category_orders={"Nhóm thu nhập": all_incomes},
            )
            fig_sc.update_traces(marker=dict(size=8, opacity=0.78, line=dict(width=0.5, color="#FFFFFF")))
            hl_pt = sc_plot[(sc_plot["Quốc gia"] == sel_highlight) & (sc_plot["Năm"] == latest_yr)]
            if not hl_pt.empty:
                fig_sc.add_trace(
                    go.Scatter(
                        x=hl_pt["Tăng trưởng GDP (%)"],
                        y=hl_pt["Lạm phát CPI (%)"],
                        mode="markers+text",
                        text=[f"{sel_highlight} ({latest_yr})"],
                        textposition="top center",
                        textfont=dict(size=12.5, color=COLORS["highlight"]),
                        name=sel_highlight,
                        marker=dict(color=COLORS["highlight"], size=13, symbol="diamond"),
                    )
                )
            fig_sc = apply_tufte_style(fig_sc, height=282)
            st.plotly_chart(fig_sc, use_container_width=True)

    r2_left, r2_right = st.columns([1.2, 1.1])
    with r2_left:
        with st.container(border=True):
            rk_h, rk_c1, rk_c2 = st.columns([1.75, 1.15, 0.9])
            with rk_h:
                st.markdown(f"**3. Xếp hạng Top/Bottom {sel_top_n} quốc gia ({latest_yr})**")
            with rk_c1:
                rk_var = st.selectbox("Biến xếp hạng", ["Tăng trưởng GDP (%)", "Lạm phát CPI (%)"], label_visibility="collapsed", key="us1_rk_v")
            with rk_c2:
                rk_dir = st.selectbox("Thứ tự", ["Top N", "Bottom N"], label_visibility="collapsed", key="us1_rk_d")

            df_rk = df_latest.dropna(subset=[rk_var]).sort_values(rk_var, ascending=(rk_dir == "Bottom N")).reset_index(drop=True)
            df_rk["Hạng"] = df_rk.index + 1
            sub_rk = df_rk.head(sel_top_n).copy()
            hl_rk = df_rk[df_rk["Quốc gia"] == sel_highlight]
            if not hl_rk.empty and sel_highlight not in sub_rk["Quốc gia"].values:
                sub_rk = pd.concat([sub_rk, hl_rk], ignore_index=True)

            sub_rk["Nhãn"] = sub_rk.apply(lambda r: f"#{int(r['Hạng'])} {r['Quốc gia']}", axis=1)
            sub_rk = sub_rk.iloc[::-1]
            b_cols = [COLORS["highlight"] if q == sel_highlight else COLORS["primary"] for q in sub_rk["Quốc gia"]]
            fig_bar = go.Figure(
                go.Bar(
                    x=sub_rk[rk_var],
                    y=sub_rk["Nhãn"],
                    orientation="h",
                    marker_color=b_cols,
                    text=sub_rk[rk_var].round(2),
                    textposition="outside",
                    textfont=dict(size=12.5),
                    hovertemplate="%{y}: %{x:.2f}%<extra></extra>",
                )
            )
            fig_bar = apply_tufte_style(fig_bar, height=290, show_legend=False)
            st.plotly_chart(fig_bar, use_container_width=True)

    with r2_right:
        with st.container(border=True):
            t1_hdr, t1_dl = st.columns([3.2, 1.1])
            with t1_hdr:
                st.markdown(
                    """
                    <div style="margin-bottom: 6px;">
                        <div style="font-size: 1.05rem; font-weight: 700; color: #0F172A; line-height: 1.3;">
                            4. So sánh 3 giai đoạn chu kỳ
                        </div>
                        <div style="font-size: 0.88rem; font-weight: 500; color: #475569; margin-top: 2px;">
                            2010-2014 · 2015-2019 · 2020-2023
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            if "period_comparison.csv" in handover_tables:
                pc_df = handover_tables["period_comparison.csv"].copy()
                var_map_vi = {
                    "GDP Growth (% Annual)": "Tăng trưởng GDP (%)",
                    "Inflation (CPI %)": "Lạm phát CPI (%)",
                    "Unemployment Rate (%)": "Tỷ lệ thất nghiệp (%)",
                    "GDP per Capita (Current USD)": "GDP bình quân (USD)",
                }
                pc_df["Chỉ số"] = pc_df["Variable"].map(var_map_vi).fillna(pc_df["Variable"])
                display_df = pc_df[["Chỉ số", "Period", "N", "Mean", "Median"]].rename(
                    columns={"Period": "Giai đoạn", "Mean": "Trung bình", "Median": "Trung vị"}
                )

                with t1_dl:
                    st.download_button(
                        "⬇ CSV",
                        data=display_df.to_csv(index=False).encode("utf-8-sig"),
                        file_name="so_sanh_3_giai_doan_chu_ky.csv",
                        mime="text/csv",
                        key="dl_tab1_period",
                        use_container_width=True,
                    )

                st.dataframe(
                    display_df.style.format({"Trung bình": "{:,.2f}", "Trung vị": "{:,.2f}"}),
                    use_container_width=True,
                    height=272,
                    hide_index=True,
                )
            else:
                tbl_df = (
                    df_latest[["Quốc gia", "Nhóm thu nhập", "Tăng trưởng GDP (%)", "Lạm phát CPI (%)"]]
                    .dropna(subset=["Tăng trưởng GDP (%)"])
                    .sort_values("Tăng trưởng GDP (%)", ascending=False)
                )

                with t1_dl:
                    st.download_button(
                        "⬇ CSV",
                        data=tbl_df.to_csv(index=False).encode("utf-8-sig"),
                        file_name=f"xep_hang_tang_truong_gdp_{latest_yr}.csv",
                        mime="text/csv",
                        key="dl_tab1_fallback",
                        use_container_width=True,
                    )

                st.dataframe(
                    tbl_df,
                    use_container_width=True,
                    height=272,
                    hide_index=True,
                )

# ------------------------------------------------------------------------------
# TAB 2: THẤT NGHIỆP & THU NHẬP (USER STORY 2 · RQ3 & RQ4)
# ------------------------------------------------------------------------------
@st.fragment
def render_tab_2():
    valid_u_s = df_latest["Tỷ lệ thất nghiệp (%)"].dropna()
    valid_p_s = df_latest["GDP bình quân (USD)"].dropna()

    med_u = float(valid_u_s.median()) if len(valid_u_s) > 0 else np.nan
    q25_u, q75_u = (valid_u_s.quantile([0.25, 0.75]).values if len(valid_u_s) > 0 else (np.nan, np.nan))
    med_p = float(valid_p_s.median()) if len(valid_p_s) > 0 else np.nan
    q25_p, q75_p = (valid_p_s.quantile([0.25, 0.75]).values if len(valid_p_s) > 0 else (np.nan, np.nan))

    hl_row2 = df_latest[df_latest["Quốc gia"] == sel_highlight]
    hl_u = hl_row2["Tỷ lệ thất nghiệp (%)"].values[0] if (not hl_row2.empty and pd.notna(hl_row2["Tỷ lệ thất nghiệp (%)"].values[0])) else np.nan
    hl_p = hl_row2["GDP bình quân (USD)"].values[0] if (not hl_row2.empty and pd.notna(hl_row2["GDP bình quân (USD)"].values[0])) else np.nan

    low_unemp_pct = int(round((valid_u_s < 5.0).mean() * 100)) if len(valid_u_s) > 0 else 0

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card(
            f"{med_u:.2f}%" if pd.notna(med_u) else "N/A",
            f"Trung vị thất nghiệp",
            f"{sel_highlight}: <b style='color:{COLORS['highlight']};'>{f'{hl_u:.2f}%' if pd.notna(hl_u) else 'Khuyết'}</b><br>IQR [{q25_u:.1f}%, {q75_u:.1f}%]" if pd.notna(med_u) else "Không có dữ liệu",
        )
    with k2:
        render_kpi_card(
            f"${med_p:,.0f}" if pd.notna(med_p) else "N/A",
            f"Trung vị GDP/người",
            f"{sel_highlight}: <b style='color:{COLORS['highlight']};'>{f'${hl_p:,.0f}' if pd.notna(hl_p) else 'Khuyết'}</b><br>IQR [${q25_p:,.0f}, ${q75_p:,.0f}]" if pd.notna(med_p) else "Không có dữ liệu",
            is_warn=True,
        )
    with k3:
        render_kpi_card(
            f"{low_unemp_pct}%",
            "Tỷ lệ thất nghiệp < 5%",
            f"<b>{int((valid_u_s < 5.0).sum())}/{len(valid_u_s)}</b> quốc gia ({latest_yr})",
        )
    with k4:
        render_kpi_card(
            f"{len(valid_u_s)} / {len(df_latest)}",
            f"Độ phủ lao động",
            f"Trên tổng số <b>{df_period['Quốc gia'].nunique()}</b> quốc gia",
        )

    r1_l2, r1_r2 = st.columns([1.3, 1.0])
    with r1_l2:
        with st.container(border=True):
            s2_h1, s2_h2 = st.columns([1.85, 1.0])
            with s2_h1:
                st.markdown("**1. Thất nghiệp (%) & GDP/người**")
            with s2_h2:
                rq3_scope = st.selectbox(
                    "Phạm vi RQ3",
                    [f"Năm {latest_yr}", f"Giai đoạn {sel_years[0]}–{sel_years[1]}"],
                    label_visibility="collapsed",
                    key="rq3_scope",
                )

            sc2_base = df_latest if rq3_scope.startswith("Năm") else df_period
            n_tot_rq3 = len(sc2_base)
            sc2 = sc2_base.dropna(subset=["Tỷ lệ thất nghiệp (%)", "GDP bình quân (USD)"]).copy()
            sc2 = sc2[sc2["GDP bình quân (USD)"] > 0]
            n_pair_rq3 = len(sc2)
            r_raw_rq3, rho_rq3 = compute_corr_metrics(sc2["Tỷ lệ thất nghiệp (%)"], sc2["GDP bình quân (USD)"])
            r_log_rq3, _ = compute_corr_metrics(sc2["Tỷ lệ thất nghiệp (%)"], np.log10(sc2["GDP bình quân (USD)"]))

            st.caption(
                f"N hợp lệ = **{n_pair_rq3:,}** (loại {n_tot_rq3 - n_pair_rq3:,} thiếu) · "
                f"Pearson gốc r = **{r_raw_rq3:+.3f}** · Pearson log10 r = **{r_log_rq3:+.3f}** · Spearman ρ = **{rho_rq3:+.3f}**"
                if pd.notna(r_raw_rq3) else "Không đủ cặp quan sát hợp lệ"
            )

            fig_sc2 = px.scatter(
                sc2,
                x="GDP bình quân (USD)",
                y="Tỷ lệ thất nghiệp (%)",
                color="Nhóm thu nhập",
                hover_name="Quốc gia",
                hover_data={"Năm": True, "GDP bình quân (USD)": ":,.2f", "Tỷ lệ thất nghiệp (%)": ":.2f"},
                log_x=True,
                color_discrete_map=BLUES_SEQ,
                category_orders={"Nhóm thu nhập": all_incomes},
            )
            fig_sc2.update_traces(marker=dict(size=8.5, opacity=0.8, line=dict(width=0.6, color="#FFFFFF")))
            hl_pt2 = sc2[(sc2["Quốc gia"] == sel_highlight) & (sc2["Năm"] == latest_yr)]
            if not hl_pt2.empty:
                fig_sc2.add_trace(
                    go.Scatter(
                        x=hl_pt2["GDP bình quân (USD)"],
                        y=hl_pt2["Tỷ lệ thất nghiệp (%)"],
                        mode="markers+text",
                        text=[f"{sel_highlight} ({latest_yr})"],
                        textposition="top center",
                        textfont=dict(size=12.5, color=COLORS["highlight"]),
                        name=f"{sel_highlight}",
                        marker=dict(color=COLORS["highlight"], size=13, symbol="diamond"),
                    )
                )
            fig_sc2.update_xaxes(title="GDP per Capita (USD hiện hành, thang log10)")
            fig_sc2 = apply_tufte_style(fig_sc2, height=282)
            st.plotly_chart(fig_sc2, use_container_width=True)

    with r1_r2:
        with st.container(border=True):
            st.markdown(f"**2. Phân phối tỷ lệ thất nghiệp theo mức thu nhập**")
            box_df = df_period[df_period["Nhóm thu nhập"].str.startswith("Q")].dropna(subset=["Tỷ lệ thất nghiệp (%)"])
            fig_box = px.box(
                box_df,
                x="Nhóm thu nhập",
                y="Tỷ lệ thất nghiệp (%)",
                color="Nhóm thu nhập",
                color_discrete_map=BLUES_SEQ,
                category_orders={"Nhóm thu nhập": [q for q in all_incomes if q.startswith("Q")]},
            )
            fig_box.update_xaxes(
                ticktext=["Q1 (Thấp)", "Q2 (TB thấp)", "Q3 (TB cao)", "Q4 (Cao)"],
                tickvals=["Q1 (Thấp nhất)", "Q2 (Trung bình thấp)", "Q3 (Trung bình cao)", "Q4 (Cao nhất)"],
                title=None,
            )
            fig_box = apply_tufte_style(fig_box, height=300, show_legend=False)
            st.plotly_chart(fig_box, use_container_width=True)

    r2_l2, r2_r2 = st.columns([1.2, 1.1])
    with r2_l2:
        with st.container(border=True):
            uh, uc1, uc2 = st.columns([1.75, 1.15, 0.9])
            with uh:
                st.markdown(f"**3. Xếp hạng Top/Bottom {sel_top_n} quốc gia ({latest_yr})**")
            with uc1:
                u_var = st.selectbox("Biến US2", ["Tỷ lệ thất nghiệp (%)", "GDP bình quân (USD)"], label_visibility="collapsed", key="u2_v")
            with uc2:
                u_dir = st.selectbox("Thứ tự US2", ["Top N", "Bottom N"], label_visibility="collapsed", key="u2_d")

            df_u2 = df_latest.dropna(subset=[u_var]).sort_values(u_var, ascending=(u_dir == "Bottom N")).reset_index(drop=True)
            df_u2["Hạng"] = df_u2.index + 1
            sub_u2 = df_u2.head(sel_top_n).copy()
            hl_u2 = df_u2[df_u2["Quốc gia"] == sel_highlight]
            if not hl_u2.empty and sel_highlight not in sub_u2["Quốc gia"].values:
                sub_u2 = pd.concat([sub_u2, hl_u2], ignore_index=True)

            sub_u2["Nhãn"] = sub_u2.apply(lambda r: f"#{int(r['Hạng'])} {r['Quốc gia']}", axis=1)
            sub_u2 = sub_u2.iloc[::-1]
            u_cols = [COLORS["highlight"] if q == sel_highlight else COLORS["primary"] for q in sub_u2["Quốc gia"]]
            fig_bu = go.Figure(
                go.Bar(
                    x=sub_u2[u_var],
                    y=sub_u2["Nhãn"],
                    orientation="h",
                    marker_color=u_cols,
                    text=sub_u2[u_var].apply(lambda v: f"{v:,.1f}"),
                    textposition="outside",
                    textfont=dict(size=12.5),
                )
            )
            fig_bu = apply_tufte_style(fig_bu, height=290, show_legend=False)
            st.plotly_chart(fig_bu, use_container_width=True)

    with r2_r2:
        with st.container(border=True):
            t2_hdr, t2_dl = st.columns([3.2, 1.1])
            with t2_hdr:
                st.markdown("**4. Thống kê thất nghiệp theo mức thu nhập**")

            if "rq3_quartile_spread.csv" in handover_tables:
                q_tbl = handover_tables["rq3_quartile_spread.csv"].rename(
                    columns={
                        "gdp_log10_quartile": "Tứ phân vị GDP/người",
                        "n_obs": "N quan sát",
                        "q25_unemp": "Q25 (%)",
                        "median_unemp": "Trung vị (%)",
                        "q75_unemp": "Q75 (%)",
                        "iqr_unemp": "IQR (%)",
                    }
                )
                display_q = q_tbl[
                    ["Tứ phân vị GDP/người", "N quan sát", "Q25 (%)", "Trung vị (%)", "Q75 (%)", "IQR (%)"]
                ].copy()

                with t2_dl:
                    st.download_button(
                        "⬇ CSV",
                        data=display_q.to_csv(index=False).encode("utf-8-sig"),
                        file_name="thong_ke_that_nghiep_nhom_thu_nhap.csv",
                        mime="text/csv",
                        key="dl_tab2_quartile",
                        use_container_width=True,
                    )

                st.dataframe(
                    display_q.style.format(
                        {"Q25 (%)": "{:.2f}", "Trung vị (%)": "{:.2f}", "Q75 (%)": "{:.2f}", "IQR (%)": "{:.2f}"}
                    ),
                    use_container_width=True,
                    height=290,
                    hide_index=True,
                )
            else:
                ts_u = (
                    df_period.groupby("Năm")["Tỷ lệ thất nghiệp (%)"]
                    .agg(median="median", q25=lambda s: s.quantile(0.25), q75=lambda s: s.quantile(0.75))
                    .reset_index()
                )

                with t2_dl:
                    st.download_button(
                        "⬇ CSV",
                        data=ts_u.to_csv(index=False).encode("utf-8-sig"),
                        file_name=f"dien_bien_that_nghiep_{sel_years[0]}_{sel_years[1]}.csv",
                        mime="text/csv",
                        key="dl_tab2_fallback",
                        use_container_width=True,
                    )

                st.dataframe(
                    ts_u,
                    use_container_width=True,
                    height=290,
                    hide_index=True,
                )


# ------------------------------------------------------------------------------
# TAB 3: DỮ LIỆU KHUYẾT (EDA DỮ LIỆU THIẾU & TRẢ LỜI RQ5)
# ------------------------------------------------------------------------------
@st.fragment
def render_tab_3():
    ind_cols = ["Tăng trưởng GDP (%)", "Lạm phát CPI (%)", "Tỷ lệ thất nghiệp (%)", "GDP bình quân (USD)"]
    total_cells = len(df_period) * len(ind_cols)
    miss_cells = int(df_period[ind_cols].isna().sum().sum())
    miss_pct = (miss_cells / total_cells * 100.0) if total_cells > 0 else 0.0
    valid_rows = int(df_period[ind_cols].dropna().shape[0])
    complete_pct = int(round((valid_rows / len(df_period)) * 100)) if len(df_period) > 0 else 0

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card(
            f"{valid_rows:,}",
            "Bản ghi đủ 4 chỉ số",
            f"Trên tổng số <b>{len(df_period):,}</b> quan sát",
        )
    with k2:
        render_kpi_card(
            f"{miss_pct:.2f}%",
            "Tỷ lệ ô dữ liệu khuyết",
            f"<b>{miss_cells:,}</b> / {total_cells:,} ô bị khuyết",
            is_warn=True,
        )
    with k3:
        render_kpi_card(
            f"{complete_pct}%",
            "Tỷ lệ bản ghi hoàn chỉnh",
            f"Đầy đủ trên <b>{df_period['Năm'].nunique()}</b> năm quan sát",
        )
    with k4:
        render_kpi_card(
            f"{df_period['Quốc gia'].nunique()}",
            "Quốc gia & vùng lãnh thổ",
            "Định danh mã quốc gia đủ 100%",
        )

    r1_l3, r1_r3 = st.columns([1.35, 1.0])
    with r1_l3:
        with st.container(border=True):
            st.markdown(f"**1. Diễn biến tỷ lệ dữ liệu khuyết (%)**")
            yr_miss = df_period.groupby("Năm")[ind_cols].apply(lambda g: g.isna().mean() * 100.0).reset_index()
            yr_melt = yr_miss.melt(id_vars=["Năm"], value_vars=ind_cols, var_name="Biến", value_name="Tỷ lệ khuyết (%)")
            fig_ym = px.line(
                yr_melt,
                x="Năm",
                y="Tỷ lệ khuyết (%)",
                color="Biến",
                markers=True,
                color_discrete_sequence=[COLORS["primary"], COLORS["highlight"], COLORS["neutral"], "#56B4E9"],
            )
            fig_ym.update_traces(line=dict(width=2.5), marker=dict(size=6))
            fig_ym = apply_tufte_style(fig_ym, height=300)
            st.plotly_chart(fig_ym, use_container_width=True)

    with r1_r3:
        with st.container(border=True):
            st.markdown("**2. Tỷ lệ khuyết (%) & Số N hợp lệ theo 4 biến cốt lõi**")
            v_stats = []
            for c in ind_cols:
                nv = int(df_period[c].notna().sum())
                mp = df_period[c].isna().mean() * 100.0
                v_stats.append({"Biến": c.replace(" (%)", "").replace(" (USD)", ""), "Khuyết (%)": mp, "Nhãn": f"{mp:.2f}% (N={nv:,})"})
            df_vs = pd.DataFrame(v_stats).sort_values("Khuyết (%)", ascending=True)
            fig_vm = go.Figure(
                go.Bar(
                    x=df_vs["Khuyết (%)"],
                    y=df_vs["Biến"],
                    orientation="h",
                    marker_color=COLORS["primary"],
                    text=df_vs["Nhãn"],
                    textposition="outside",
                    textfont=dict(size=12.5),
                )
            )
            fig_vm = apply_tufte_style(fig_vm, height=300, show_legend=False)
            fig_vm.update_xaxes(range=[0, max(22, df_vs["Khuyết (%)"].max() * 1.48)])
            st.plotly_chart(fig_vm, use_container_width=True)

    r2_l3, r2_r3 = st.columns([1.0, 1.35])
    r2_l3, r2_r3 = st.columns([1.0, 1.35])
    with r2_l3:
        with st.container(border=True):
            t3_l_hdr, t3_l_dl = st.columns([3.0, 1.15])
            with t3_l_hdr:
                st.markdown("**3. Bảng số quan sát hợp lệ theo nhóm thu nhập**")

            rows_q = []
            for inc in all_incomes:
                sub = df_period[df_period["Nhóm thu nhập"] == inc]
                if sub.empty:
                    continue
                rows_q.append(
                    {
                        "Nhóm": inc.split(" ")[0] if inc.startswith("Q") else "Khuyết GDP",
                        "Tổng dòng": len(sub),
                        "N Thất nghiệp": int(sub["Tỷ lệ thất nghiệp (%)"].notna().sum()),
                        "N Lạm phát": int(sub["Lạm phát CPI (%)"].notna().sum()),
                        "% Khuyết TB": f"{sub[ind_cols].isna().mean().mean() * 100:.1f}%",
                    }
                )
            df_rows_q = pd.DataFrame(rows_q)

            with t3_l_dl:
                st.download_button(
                    "⬇ CSV",
                    data=df_rows_q.to_csv(index=False).encode("utf-8-sig"),
                    file_name=f"so_quan_sat_hop_le_nhom_thu_nhap_{sel_years[0]}_{sel_years[1]}.csv",
                    mime="text/csv",
                    key="dl_tab3_valid_n",
                    use_container_width=True,
                )

            st.dataframe(df_rows_q, use_container_width=True, height=265, hide_index=True)

    with r2_r3:
        with st.container(border=True):
            t3_r_hdr, t3_r_dl = st.columns([3.3, 1.05])
            with t3_r_hdr:
                st.markdown("**4. Bảng kiểm định chất lượng toàn bộ 16 cột**")

            if "data_quality_summary.csv" in handover_tables:
                dq_df = handover_tables["data_quality_summary.csv"][
                    ["column_name", "role", "valid_count", "missing_count", "missing_pct", "missing_warning"]
                ].rename(
                    columns={
                        "column_name": "Tên cột chuẩn",
                        "role": "Vai trò",
                        "valid_count": "N hợp lệ",
                        "missing_count": "Ô khuyết",
                        "missing_pct": "% Khuyết",
                        "missing_warning": "Đánh giá",
                    }
                )

                with t3_r_dl:
                    st.download_button(
                        "⬇ CSV",
                        data=dq_df.to_csv(index=False).encode("utf-8-sig"),
                        file_name="kiem_dinh_chat_luong_16_cot.csv",
                        mime="text/csv",
                        key="dl_tab3_dq",
                        use_container_width=True,
                    )

                st.dataframe(
                    dq_df.style.format({"% Khuyết": "{:.2f}%"}),
                    use_container_width=True,
                    height=265,
                    hide_index=True,
                )
            else:
                st.info("Chưa nạp được tệp `outputs/tables/data_quality_summary.csv`.")


# ------------------------------------------------------------------------------
# TAB 4: BẢN ĐỒ KHÔNG GIAN (MỞ RỘNG · TV2 + PHƯƠNG ÁN DỰ PHÒNG)
# ------------------------------------------------------------------------------
@st.fragment
def render_tab_4():
    ind_cols = ["Tăng trưởng GDP (%)", "Lạm phát CPI (%)", "Tỷ lệ thất nghiệp (%)", "GDP bình quân (USD)"]

    c_m1, c_m2, c_m3, c_m4 = st.columns([1.15, 0.85, 1.15, 1.25])
    with c_m1:
        with st.container(border=True):
            map_var = st.selectbox("1. Chọn chỉ số hiển thị", ind_cols, index=2, key="m_var")
    with c_m2:
        with st.container(border=True):
            map_year = st.selectbox("2. Chọn năm", sorted(df_base["Năm"].unique(), reverse=True), index=0, key="m_yr")
    with c_m3:
        st.markdown("**Chế độ hiển thị**")
        map_mode = st.radio(
            "Chế độ hiển thị",
            ["Bản đồ thế giới", "Biểu đồ xếp hạng"],
            horizontal=True,
            label_visibility="collapsed",
            key="map_mode",
        )

    df_map = df_base[df_base["Năm"] == map_year].dropna(subset=[map_var])
    med_m = df_map[map_var].median() if not df_map.empty else np.nan
    hl_m_row = df_map[df_map["Quốc gia"] == sel_highlight]
    hl_m_val = hl_m_row[map_var].values[0] if not hl_m_row.empty else np.nan

    with c_m4:
        render_kpi_card(
            f"{med_m:,.2f}" if pd.notna(med_m) else "N/A",
            f"Trung vị {map_var.split(' (')[0]}",
            f"{sel_highlight}: <b style='color:{COLORS['highlight']};'>{f'{hl_m_val:,.2f}' if pd.notna(hl_m_val) else 'Khuyết'}</b> · <b>{len(df_map)}</b> quốc gia",
        )

    with st.container(border=True):
        if map_mode == "Bản đồ thế giới" and not df_map.empty:
            st.markdown("**Bản đồ không gian**")
            fig_choro = build_choropleth_fig(
                df_map[["Mã ISO", "Quốc gia", "Nhóm thu nhập", "iso2_upper", map_var]],
                map_var,
            )
            st.plotly_chart(fig_choro, use_container_width=True)
        else:
            hdr_left, hdr_right = st.columns([4, 1])
            with hdr_right:
                top_n_map = st.selectbox(
                    "Số lượng Top",
                    [10, 15, 20, 25, 30],
                    index=2,  # Mặc định chọn Top 20
                    format_func=lambda x: f"Top {x}",
                    label_visibility="collapsed",
                    key="map_top_n",
                )
            with hdr_left:
                st.markdown(f"**Biểu đồ Top {top_n_map}**")

            df_sorted = df_map.sort_values(map_var, ascending=False).head(top_n_map).copy()
            hl_fb = df_map[df_map["Quốc gia"] == sel_highlight]
            if not hl_fb.empty and sel_highlight not in df_sorted["Quốc gia"].values:
                df_sorted = pd.concat([df_sorted, hl_fb], ignore_index=True)

            df_fb = df_sorted.sort_values(map_var, ascending=True)
            fb_cols = [COLORS["highlight"] if q == sel_highlight else COLORS["primary"] for q in df_fb["Quốc gia"]]
            # Tự động co giãn chiều cao nhẹ theo số lượng cột để luôn thoáng mắt
            bar_height = max(440, min(620, top_n_map * 21))

            fig_fb = go.Figure(
                go.Bar(
                    x=df_fb[map_var],
                    y=df_fb["Quốc gia"],
                    orientation="h",
                    marker_color=fb_cols,
                    text=df_fb[map_var].apply(lambda v: f"{v:,.1f}"),
                    textposition="outside",
                    textfont=dict(size=12.5),
                )
            )
            fig_fb = apply_tufte_style(fig_fb, height=bar_height, show_legend=False)
            st.plotly_chart(fig_fb, use_container_width=True)


if active_idx == 1:
    render_tab_1()
elif active_idx == 2:
    render_tab_2()
elif active_idx == 3:
    render_tab_3()
elif active_idx == 4:
    render_tab_4()