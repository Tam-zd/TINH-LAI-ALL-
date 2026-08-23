import streamlit as st
from datetime import date
from dateutil.relativedelta import relativedelta
import pandas as pd
import plotly.graph_objects as go

# ============================================================
# CẤU HÌNH TRANG
# ============================================================

st.set_page_config(
    page_title="Tính tiền gửi tiết kiệm",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# THEME MÀU & CSS (Fintech / Modern Dashboard / Glassmorphism)
# ============================================================

NAVY = "#1E3A8A"
NAVY_DARK = "#0F2557"
BLUE = "#0D6EFD"
GREEN = "#0F9D58"
GREEN_BG = "#E6F7EE"
RED = "#D93025"
RED_BG = "#FDECEA"
ORANGE = "#E8830F"
ORANGE_BG = "#FFF4E5"
INK = "#0F172A"
MUTED = "#64748B"

st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }}

    /* ---------- Nền tổng thể ---------- */
    .stApp {{
        background: linear-gradient(180deg, #F4F7FE 0%, #EEF2FA 100%);
    }}

    /* ---------- Header ---------- */
    .app-header {{
        background: linear-gradient(135deg, {NAVY} 0%, {NAVY_DARK} 100%);
        padding: 28px 32px;
        border-radius: 18px;
        margin-bottom: 24px;
        box-shadow: 0 10px 30px rgba(15, 37, 87, 0.25);
        position: relative;
        overflow: hidden;
    }}
    .app-header::after {{
        content: "";
        position: absolute;
        top: -50px; right: -50px;
        width: 200px; height: 200px;
        background: radial-gradient(circle, rgba(255,255,255,0.12) 0%, transparent 70%);
        border-radius: 50%;
    }}
    .main-title {{
        font-size: 30px; font-weight: 800; color: #FFFFFF;
        margin-bottom: 4px; letter-spacing: -0.3px;
    }}
    .sub-title {{
        color: rgba(255,255,255,0.75); font-size: 15px; font-weight: 400;
    }}

    /* ---------- Glass card container ---------- */
    div[data-testid="stVerticalBlockBorderWrapper"] {{
        border-radius: 16px !important;
        border: 1px solid rgba(30, 58, 138, 0.10) !important;
        background: rgba(255, 255, 255, 0.75) !important;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 18px rgba(15, 23, 42, 0.06);
        transition: box-shadow 0.25s ease, transform 0.25s ease;
    }}
    div[data-testid="stVerticalBlockBorderWrapper"]:hover {{
        box-shadow: 0 10px 28px rgba(15, 23, 42, 0.10);
    }}

    .section-title {{
        font-size: 17px; font-weight: 700; color: {NAVY};
        display: flex; align-items: center; gap: 8px;
        margin-bottom: 4px;
    }}

    /* ---------- Metric mặc định (fallback) ---------- */
    div[data-testid="stMetric"] {{
        background: rgba(255,255,255,0.6);
        border: 1px solid rgba(30,58,138,0.08);
        border-radius: 14px;
        padding: 14px 16px;
    }}
    div[data-testid="stMetricValue"] {{ font-size: 26px; font-weight: 800; color: {INK}; }}
    div[data-testid="stMetricLabel"] {{ font-size: 13px; color: {MUTED}; font-weight: 600; }}

    /* ---------- Custom metric cards ---------- */
    .metric-card {{
        border-radius: 16px;
        padding: 18px 20px;
        border: 1px solid rgba(15,23,42,0.06);
        box-shadow: 0 4px 14px rgba(15,23,42,0.05);
        height: 100%;
        transition: transform 0.2s ease;
    }}
    .metric-card:hover {{ transform: translateY(-2px); }}
    .metric-card .m-label {{
        font-size: 12.5px; font-weight: 700; letter-spacing: 0.2px;
        text-transform: uppercase; opacity: 0.75; margin-bottom: 6px;
    }}
    .metric-card .m-value {{ font-size: 25px; font-weight: 800; line-height: 1.2; }}
    .metric-card .m-sub {{ font-size: 12.5px; margin-top: 4px; opacity: 0.8; }}

    .metric-neutral {{ background: #FFFFFF; color: {INK}; }}
    .metric-neutral .m-label {{ color: {MUTED}; }}
    .metric-neutral .m-value {{ color: {NAVY}; }}

    .metric-positive {{ background: {GREEN_BG}; color: {GREEN}; border-color: rgba(15,157,88,0.25); }}
    .metric-positive .m-label {{ color: {GREEN}; }}
    .metric-positive .m-value {{ color: {GREEN}; }}

    .metric-warning {{ background: {ORANGE_BG}; color: {ORANGE}; border-color: rgba(232,131,15,0.25); }}
    .metric-warning .m-label {{ color: {ORANGE}; }}
    .metric-warning .m-value {{ color: {ORANGE}; }}

    .metric-negative {{ background: {RED_BG}; color: {RED}; border-color: rgba(217,48,37,0.25); }}
    .metric-negative .m-label {{ color: {RED}; }}
    .metric-negative .m-value {{ color: {RED}; }}

    /* ---------- Result / hero box ---------- */
    .hero-box {{
        border-radius: 18px;
        padding: 26px 28px;
        background: linear-gradient(135deg, {NAVY} 0%, {BLUE} 100%);
        color: white;
        box-shadow: 0 10px 26px rgba(13,110,253,0.25);
        margin-bottom: 18px;
    }}
    .hero-box .hero-label {{ font-size: 14px; opacity: 0.85; font-weight: 600; }}
    .hero-box .hero-value {{ font-size: 34px; font-weight: 800; margin: 4px 0 10px 0; }}
    .hero-box .hero-detail {{ font-size: 14px; opacity: 0.92; line-height: 1.7; }}

    .hero-box.negative {{ background: linear-gradient(135deg, #B3261E 0%, {RED} 100%); box-shadow: 0 10px 26px rgba(217,48,37,0.25); }}
    .hero-box.warning {{ background: linear-gradient(135deg, #C56A00 0%, {ORANGE} 100%); box-shadow: 0 10px 26px rgba(232,131,15,0.25); }}

    /* ---------- badges ---------- */
    .badge {{
        display: inline-block; padding: 5px 14px; border-radius: 999px;
        font-size: 13px; font-weight: 700; margin-bottom: 6px;
    }}
    .badge-red {{ background: {RED_BG}; color: {RED}; }}
    .badge-green {{ background: {GREEN_BG}; color: {GREEN}; }}
    .badge-orange {{ background: {ORANGE_BG}; color: {ORANGE}; }}

    /* ---------- buttons ---------- */
    .stButton>button {{
        border-radius: 10px;
        font-weight: 600;
    }}
    div[data-testid="stTabs"] button[aria-selected="true"] {{
        color: {NAVY}; font-weight: 700;
    }}

    hr {{ margin: 1.2em 0; opacity: 0.15; }}
</style>
""", unsafe_allow_html=True)


# ============================================================
# HÀM ĐỊNH DẠNG
# ============================================================

def format_money(value: float) -> str:
    return f"{round(value):,.0f} VNĐ"


def format_million(value: float) -> str:
    return f"{value:,.2f} triệu đồng"


def auto_label(v: float) -> str:
    """Đổi số tiền VNĐ thành nhãn rút gọn kiểu Việt Nam: 50 triệu / 1.5 tỷ / 200 nghìn..."""
    v = float(v)
    if v >= 1_000_000_000:
        return f"{v / 1_000_000_000:g} tỷ"
    if v >= 1_000_000:
        return f"{v / 1_000_000:g} triệu"
    if v >= 1_000:
        return f"{v / 1_000:g} nghìn"
    return f"{v:g} đồng"


def metric_card(label, value, sub=None, variant="neutral", icon=""):
    """Render 1 thẻ metric tuỳ biến (thay cho st.metric mặc định) với màu theo ngữ cảnh."""
    sub_html = f'<div class="m-sub">{sub}</div>' if sub else ""
    st.markdown(
        f"""
        <div class="metric-card metric-{variant}">
            <div class="m-label">{icon} {label}</div>
            <div class="m-value">{value}</div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True
    )


# Hiểu các cách gõ: "50000000", "50 triệu", "1.5 tỷ", "200k"...
import re as _re

_SUFFIX_MULT = {
    "": 1, "d": 1, "dong": 1, "đ": 1, "đồng": 1,
    "k": 1_000, "nghin": 1_000, "nghìn": 1_000,
    "tr": 1_000_000, "trieu": 1_000_000, "triệu": 1_000_000, "m": 1_000_000,
    "ty": 1_000_000_000, "tỷ": 1_000_000_000, "b": 1_000_000_000,
}
_PARSE_RE = _re.compile(r"^([\d]*\.?[\d]+)\s*([^\d\s]*)$", _re.UNICODE)


def parse_smart_amount(text: str):
    """'50 triệu' / '1.5 tỷ' / '200k' / '500000000' -> số VNĐ (float) hoặc None nếu không hiểu."""
    if not text:
        return None
    t = text.strip().lower().replace(",", "").replace("vnđ", "").replace("vnd", "").strip()
    m = _PARSE_RE.match(t)
    if not m:
        return None
    num_str, suffix = m.groups()
    suffix = suffix.strip()
    if suffix not in _SUFFIX_MULT:
        return None
    try:
        number = float(num_str)
    except ValueError:
        return None
    return number * _SUFFIX_MULT[suffix]


# ============================================================
# HẰNG SỐ KỲ HẠN
# ============================================================

TERM_OPTIONS = {
    "Không kỳ hạn": 0,
    "1 tháng": 1, "2 tháng": 2, "3 tháng": 3,
    "6 tháng": 6, "9 tháng": 9, "12 tháng": 12,
    "18 tháng": 18, "24 tháng": 24, "36 tháng": 36
}


# ============================================================
# HÀM LÕI TÍNH TOÁN (giữ nguyên 100% logic tài chính so với bản gốc)
# ============================================================

def get_maturity_date(start_date, term_months):
    """Ngày đáo hạn. Không kỳ hạn -> None."""
    if term_months == 0:
        return None
    return start_date + relativedelta(months=term_months)


def get_days(start_date, end_date):
    """Số ngày tính lãi: từ ngày gửi đến TRƯỚC 1 ngày đáo hạn/rút."""
    return (end_date - start_date).days


def simple_interest(principal, annual_rate_percent, days):
    """Lãi đơn: Gốc x Lãi suất năm x Số ngày / 365."""
    if days <= 0:
        return 0.0
    return principal * (annual_rate_percent / 100) * days / 365


def monthly_breakdown(principal, annual_rate_percent, start_date, end_date):
    """
    Chia [start_date, end_date) thành các đoạn theo từng tháng để tính lãi.
    Trả về (tổng lãi, danh sách kỳ). Mỗi kỳ có cờ full_month cho biết
    kỳ đó đã tròn 1 tháng hay là đoạn lẻ cuối cùng (chưa đến kỳ trả lãi).
    """
    rows = []
    total_interest = 0.0
    current = start_date

    while current < end_date:
        next_month = current + relativedelta(months=1)
        period_end = min(next_month, end_date)
        days = get_days(current, period_end)
        interest = simple_interest(principal, annual_rate_percent, days)
        total_interest += interest

        rows.append({
            "Kỳ": len(rows) + 1,
            "Từ ngày": current.strftime("%d/%m/%Y"),
            "Đến trước ngày": period_end.strftime("%d/%m/%Y"),
            "Số ngày": days,
            "Tiền lãi": interest,
            "full_month": period_end == next_month
        })
        current = period_end

    return total_interest, rows


def renewal_periods(principal, term_rate, non_term_rate, start_date, withdrawal_date, term_months):
    """
    Tự động tái tục theo đúng kỳ hạn ban đầu cho tới ngày rút.

    Nếu kỳ CUỐI CÙNG bị rút giữa chừng (chưa tới ngày đáo hạn của kỳ tái
    tục đó) thì đoạn đó phải hưởng lãi suất KHÔNG kỳ hạn (đúng theo quy
    tắc "rút trước hạn -> lãi suất không kỳ hạn").
    """
    periods = []
    current_start = start_date

    while current_start < withdrawal_date:
        maturity = current_start + relativedelta(months=term_months)
        period_end = min(maturity, withdrawal_date)
        is_full_period = period_end == maturity

        applied_rate = term_rate if is_full_period else non_term_rate
        days = get_days(current_start, period_end)
        interest = simple_interest(principal, applied_rate, days)

        periods.append({
            "Kỳ": len(periods) + 1,
            "Ngày bắt đầu": current_start,
            "Ngày kết thúc": period_end,
            "Số ngày": days,
            "Lãi suất áp dụng": applied_rate,
            "Tiền lãi": interest,
            "Đủ kỳ hạn": is_full_period
        })
        current_start = period_end

    return periods


# ============================================================
# HÀM VẼ BIỂU ĐỒ (Plotly)
# ============================================================

def render_donut_chart(principal, interest):
    """Biểu đồ Donut: tỷ trọng Tiền gốc vs Tiền lãi."""
    fig = go.Figure(data=[go.Pie(
        labels=["Tiền gốc", "Tiền lãi"],
        values=[principal, max(interest, 0)],
        hole=0.62,
        marker=dict(colors=[NAVY, GREEN], line=dict(color="#FFFFFF", width=2)),
        textinfo="percent",
        textfont=dict(size=14, color="white", family="Inter"),
        hovertemplate="%{label}: %{value:,.0f} VNĐ (%{percent})<extra></extra>",
    )])
    total = principal + max(interest, 0)
    fig.update_layout(
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.15, xanchor="center", x=0.5),
        margin=dict(t=10, b=10, l=10, r=10),
        height=320,
        annotations=[dict(
            text=f"<b>{auto_label(total)}</b><br><span style='font-size:11px;color:#64748B'>Tổng giá trị</span>",
            x=0.5, y=0.5, showarrow=False, font=dict(size=16, color=NAVY, family="Inter")
        )],
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig, use_container_width=True)


def render_growth_chart(principal, timeline):
    """
    Biểu đồ tăng trưởng dòng tiền qua các kỳ.
    timeline: list các dict {"label": str, "date": date, "lai_ky": float}
    Vẽ: cột = tiền lãi từng kỳ, đường = giá trị luỹ kế (gốc + lãi cộng dồn).
    """
    if not timeline:
        st.info("Không có dữ liệu theo kỳ để vẽ biểu đồ.")
        return

    labels = [t["label"] for t in timeline]
    lai_ky = [t["lai_ky"] for t in timeline]
    cumulative = []
    running = principal
    for v in lai_ky:
        running += v
        cumulative.append(running)

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=labels, y=lai_ky, name="Tiền lãi theo kỳ",
        marker_color=BLUE, opacity=0.85,
        hovertemplate="%{x}<br>Lãi kỳ: %{y:,.0f} VNĐ<extra></extra>",
        yaxis="y"
    ))
    fig.add_trace(go.Scatter(
        x=labels, y=cumulative, name="Giá trị luỹ kế (gốc + lãi)",
        mode="lines+markers", line=dict(color=GREEN, width=3),
        marker=dict(size=7),
        hovertemplate="%{x}<br>Luỹ kế: %{y:,.0f} VNĐ<extra></extra>",
        yaxis="y2"
    ))
    fig.update_layout(
        height=380,
        margin=dict(t=30, b=10, l=10, r=10),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
        xaxis=dict(title=None),
        yaxis=dict(title="Tiền lãi / kỳ (VNĐ)", showgrid=True, gridcolor="rgba(15,23,42,0.06)"),
        yaxis2=dict(title="Giá trị luỹ kế (VNĐ)", overlaying="y", side="right", showgrid=False),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        hovermode="x unified",
    )
    st.plotly_chart(fig, use_container_width=True)


def render_dataframe_bank_style(df, currency_cols=None, date_cols=None, rate_cols=None):
    """Hiển thị bảng dữ liệu theo phong cách báo cáo ngân hàng: tiền tệ/ngày/tỷ lệ được định dạng, canh phải cho cột số."""
    currency_cols = currency_cols or []
    date_cols = date_cols or []
    rate_cols = rate_cols or []

    column_config = {}
    for c in currency_cols:
        if c in df.columns:
            column_config[c] = st.column_config.NumberColumn(c, format="%,.0f ₫")
    for c in date_cols:
        if c in df.columns:
            column_config[c] = st.column_config.DateColumn(c, format="DD/MM/YYYY")
    for c in rate_cols:
        if c in df.columns:
            column_config[c] = st.column_config.NumberColumn(c, format="%.2f %%")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config=column_config
    )


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '''
    <div class="app-header">
        <div class="main-title">🏦 Hệ thống tính tiền gửi tiết kiệm</div>
        <div class="sub-title">Mô phỏng tiền gốc, tiền lãi, đáo hạn, rút trước hạn và tự động tái tục</div>
    </div>
    ''',
    unsafe_allow_html=True
)

# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    st.markdown(f"<div style='font-size:18px;font-weight:800;color:{NAVY};'>⚙️ Cấu hình hệ thống</div>", unsafe_allow_html=True)
    st.selectbox("Cơ sở tính lãi", [365], index=0, help="Phiên bản này dùng 365 ngày/năm.")
    st.divider()
    st.info(
        """
        **Quy tắc tính:**

        • Lãi theo số ngày thực tế.

        • Không tính ngày đáo hạn/ngày rút tiền.

        • Rút trước hạn (kể cả rút giữa một kỳ tái tục) → toàn bộ
          thời gian của kỳ đó dùng lãi suất **không kỳ hạn**.

        • Đến hạn không rút → tự động tái tục đúng kỳ hạn ban đầu.
        """
    )

# ============================================================
# 1️⃣ NHẬP TIỀN GỬI
# ============================================================

with st.container(border=True):
    st.markdown('<div class="section-title">💰 1. Số tiền gửi</div>', unsafe_allow_html=True)

    DEFAULT_AMOUNT = 500_000_000.0

    if "so_tien_goc" not in st.session_state:
        st.session_state.so_tien_goc = DEFAULT_AMOUNT
    if "so_tien_text" not in st.session_state:
        st.session_state.so_tien_text = f"{DEFAULT_AMOUNT:,.0f}"

    def _set_amount(new_val: float):
        new_val = max(float(new_val), 0.0)
        st.session_state.so_tien_goc = new_val
        st.session_state.so_tien_text = f"{new_val:,.0f}"

    def _on_change_amount_text():
        val = parse_smart_amount(st.session_state.so_tien_text)
        if val is not None:
            _set_amount(val)
        else:
            st.session_state.so_tien_text = f"{st.session_state.so_tien_goc:,.0f}"

    c_input, c_reset = st.columns([4, 1])
    with c_input:
        st.text_input(
            "Nhập số tiền (vd: 500000000, 50 triệu, 1.5 tỷ, 200k...)",
            key="so_tien_text",
            on_change=_on_change_amount_text,
        )
    with c_reset:
        st.write("")
        st.button("↺ Đặt lại", on_click=_set_amount, args=(DEFAULT_AMOUNT,), use_container_width=True)

    st.caption(
        f"➡️ Số tiền đang chọn: **{format_money(st.session_state.so_tien_goc)}** "
        f"(≈ {auto_label(st.session_state.so_tien_goc)})"
    )

    QUICK_AMOUNTS = [50_000_000, 100_000_000, 200_000_000, 500_000_000, 1_000_000_000, 2_000_000_000]
    st.caption("Chọn nhanh:")
    quick_cols = st.columns(len(QUICK_AMOUNTS))
    for i, amt in enumerate(QUICK_AMOUNTS):
        quick_cols[i].button(
            auto_label(amt), use_container_width=True, key=f"quick_{amt}",
            on_click=_set_amount, args=(amt,)
        )

    st.caption("⚡ Điều chỉnh nhanh:")
    adj_cols = st.columns(6)
    for col, nhan, delta in zip(
        adj_cols,
        ["➕1tr", "➕10tr", "➕50tr", "➖1tr", "➖10tr", "➖50tr"],
        [1_000_000, 10_000_000, 50_000_000, -1_000_000, -10_000_000, -50_000_000]
    ):
        col.button(
            nhan, key=f"delta_{delta}", use_container_width=True,
            on_click=_set_amount, args=(st.session_state.so_tien_goc + delta,)
        )

st.write("")

# ============================================================
# 2️⃣ KỲ HẠN / LÃI SUẤT / NGÀY
# ============================================================

with st.container(border=True):
    st.markdown('<div class="section-title">📅 2. Kỳ hạn, lãi suất &amp; thời gian gửi</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        term_text = st.selectbox("📅 Kỳ hạn gửi tiền", list(TERM_OPTIONS.keys()), index=3)
        term_months = TERM_OPTIONS[term_text]

    with col2:
        term_rate = st.number_input(
            "📈 Lãi suất có kỳ hạn (%/năm)",
            min_value=0.0, max_value=100.0, value=5.0, step=0.01, format="%.2f"
        )
        non_term_rate = st.number_input(
            "📉 Lãi suất không kỳ hạn (%/năm)",
            min_value=0.0, max_value=100.0, value=0.2, step=0.01, format="%.2f"
        )
        loan_rate = st.number_input(
            "🏦 Lãi suất vay cầm cố sổ tiết kiệm (%/năm)",
            min_value=0.0, max_value=100.0, value=8.0, step=0.01, format="%.2f",
            help="Dùng để so sánh: nếu cần tiền trước hạn, nên rút sổ hay vay cầm cố chính sổ đó?"
        )

    with col3:
        start_date = st.date_input("📌 Ngày gửi tiền", value=date.today())
        withdrawal_date = st.date_input(
            "🏧 Ngày rút tiền",
            value=date.today() + relativedelta(months=3)
        )

    if term_months > 0:
        preview_maturity = get_maturity_date(start_date, term_months)
        st.write("")
        c1, c2, c3 = st.columns(3)
        with c1:
            metric_card("Ngày gửi", start_date.strftime("%d/%m/%Y"), variant="neutral", icon="📌")
        with c2:
            metric_card("Ngày đáo hạn (lần đầu)", preview_maturity.strftime("%d/%m/%Y"), variant="neutral", icon="🏁")
        with c3:
            if withdrawal_date < preview_maturity:
                metric_card("Trạng thái", "RÚT TRƯỚC HẠN", variant="negative", icon="⚠️")
            elif withdrawal_date == preview_maturity:
                metric_card("Trạng thái", "ĐÚNG NGÀY ĐÁO HẠN", variant="positive", icon="✅")
            else:
                metric_card("Trạng thái", "TÁI TỤC", variant="warning", icon="🔄")

st.write("")

# ============================================================
# 3️⃣ PHƯƠNG THỨC NHẬN LÃI
# ============================================================

with st.container(border=True):
    st.markdown('<div class="section-title">💵 3. Phương thức nhận tiền lãi</div>', unsafe_allow_html=True)
    interest_method = st.radio(
        "Chọn cách nhận tiền lãi (áp dụng khi gửi đủ kỳ hạn):",
        ["💵 Nhận lãi trước", "📆 Nhận lãi hàng tháng", "🏁 Nhận lãi cuối kỳ"],
        horizontal=True,
        label_visibility="collapsed"
    )

st.write("")
calculate_button = st.button("🧮 TÍNH TOÁN", type="primary", use_container_width=True)
st.divider()

# ============================================================
# XỬ LÝ TÍNH TOÁN + HIỂN THỊ (Tabs: Tổng quan / Bảng chi tiết / So sánh / Biểu đồ)
# ============================================================

if calculate_button:

    principal = st.session_state.so_tien_goc

    if principal <= 0:
        st.error("Số tiền gửi phải lớn hơn 0.")
        st.stop()

    if withdrawal_date <= start_date:
        st.error("Ngày rút tiền phải lớn hơn ngày gửi tiền.")
        st.stop()

    tab_overview, tab_table, tab_compare, tab_chart = st.tabs(
        ["📊 Tổng quan", "📋 Bảng dòng tiền chi tiết", "⚖️ So sánh Vay cầm cố vs Rút trước hạn", "📈 Biểu đồ tăng trưởng"]
    )

    # --------------------------------------------------------
    # KHÔNG KỲ HẠN
    # --------------------------------------------------------
    if term_months == 0:

        days = get_days(start_date, withdrawal_date)
        interest = simple_interest(principal, non_term_rate, days)
        total_receive = principal + interest

        detail_df = pd.DataFrame([{
            "Loại tiền gửi": "Không kỳ hạn",
            "Ngày gửi": start_date,
            "Ngày rút": withdrawal_date,
            "Số ngày": days,
            "Lãi suất áp dụng (%/năm)": non_term_rate,
            "Tiền gốc (VNĐ)": round(principal),
            "Tiền lãi (VNĐ)": round(interest),
            "Tổng nhận (VNĐ)": round(total_receive)
        }])

        with tab_overview:
            st.warning("Tiền gửi không kỳ hạn → áp dụng lãi suất không kỳ hạn cho toàn bộ thời gian.")
            c1, c2, c3, c4 = st.columns(4)
            with c1: metric_card("Tiền gốc", format_million(principal / 1_000_000), variant="neutral", icon="🏦")
            with c2: metric_card("Số ngày gửi", f"{days} ngày", variant="neutral", icon="🗓️")
            with c3: metric_card("Tiền lãi", format_million(interest / 1_000_000), variant="positive", icon="📈")
            with c4: metric_card("Tổng nhận", format_million(total_receive / 1_000_000), variant="positive", icon="💰")

            colA, colB = st.columns([1.3, 1])
            with colA:
                st.markdown(
                    f"""
                    <div class="hero-box">
                        <div class="hero-label">TỔNG SỐ TIỀN NHẬN ĐƯỢC</div>
                        <div class="hero-value">{format_money(total_receive)}</div>
                        <div class="hero-detail">
                            Gốc: {format_money(principal)} &nbsp;|&nbsp; Lãi: {format_money(interest)}<br>
                            Lãi suất áp dụng: {non_term_rate:.2f}%/năm &nbsp;|&nbsp; Số ngày: {days} ngày
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            with colB:
                render_donut_chart(principal, interest)

            st.download_button(
                "⬇️ Tải kết quả (CSV)",
                detail_df.to_csv(index=False).encode("utf-8-sig"),
                file_name="ket_qua_tiet_kiem.csv",
                mime="text/csv"
            )

        with tab_table:
            st.markdown("##### 📋 Chi tiết dòng tiền")
            render_dataframe_bank_style(
                detail_df,
                currency_cols=["Tiền gốc (VNĐ)", "Tiền lãi (VNĐ)", "Tổng nhận (VNĐ)"],
                date_cols=["Ngày gửi", "Ngày rút"],
                rate_cols=["Lãi suất áp dụng (%/năm)"]
            )

        with tab_compare:
            st.info("Tiền gửi không kỳ hạn không phát sinh trường hợp rút trước hạn / vay cầm cố, nên không có dữ liệu so sánh.")

        with tab_chart:
            timeline = [{"label": "Không kỳ hạn", "date": withdrawal_date, "lai_ky": interest}]
            render_growth_chart(principal, timeline)

        st.stop()

    # --------------------------------------------------------
    # CÓ KỲ HẠN
    # --------------------------------------------------------
    maturity_date = get_maturity_date(start_date, term_months)
    early_withdrawal = withdrawal_date < maturity_date
    exact_maturity = withdrawal_date == maturity_date

    # ---------------- RÚT TRƯỚC HẠN (kỳ đầu tiên) ----------------
    if early_withdrawal:
        days = get_days(start_date, withdrawal_date)
        interest = simple_interest(principal, non_term_rate, days)
        total_receive = principal + interest

        detail_df = pd.DataFrame([{
            "Trạng thái": "Rút trước hạn",
            "Ngày gửi": start_date,
            "Ngày rút": withdrawal_date,
            "Số ngày": days,
            "Lãi suất áp dụng (%/năm)": non_term_rate,
            "Tiền gốc (VNĐ)": round(principal),
            "Tiền lãi (VNĐ)": round(interest),
            "Tổng nhận (VNĐ)": round(total_receive)
        }])

        # ---- Tính toán tư vấn vay cầm cố (giữ nguyên logic gốc) ----
        days_full_term = get_days(start_date, maturity_date)
        days_remaining = get_days(withdrawal_date, maturity_date)
        value_A_at_maturity = principal + interest
        interest_if_hold_to_maturity = simple_interest(principal, term_rate, days_full_term)
        loan_cost = simple_interest(principal, loan_rate, days_remaining)
        value_B_at_maturity = principal + interest_if_hold_to_maturity - loan_cost
        chenh_lech = value_B_at_maturity - value_A_at_maturity

        with tab_overview:
            st.markdown('<span class="badge badge-red">⚠️ KHÁCH HÀNG RÚT TRƯỚC HẠN</span>', unsafe_allow_html=True)
            st.warning(
                f"Toàn bộ **{days} ngày** gửi được tính lại theo lãi suất không kỳ hạn "
                f"**{non_term_rate:.2f}%/năm**, không phụ thuộc phương thức nhận lãi đã chọn ban đầu."
            )

            c1, c2, c3, c4 = st.columns(4)
            with c1: metric_card("Tiền gốc", format_million(principal / 1_000_000), variant="neutral", icon="🏦")
            with c2: metric_card("Số ngày gửi", f"{days} ngày", variant="neutral", icon="🗓️")
            with c3: metric_card("Tiền lãi", format_million(interest / 1_000_000), variant="warning", icon="📉")
            with c4: metric_card("Tổng nhận", format_million(total_receive / 1_000_000), variant="negative", icon="💸")

            colA, colB = st.columns([1.3, 1])
            with colA:
                st.markdown(
                    f"""
                    <div class="hero-box negative">
                        <div class="hero-label">TỔNG SỐ TIỀN NHẬN ĐƯỢC (RÚT TRƯỚC HẠN)</div>
                        <div class="hero-value">{format_money(total_receive)}</div>
                        <div class="hero-detail">
                            Gốc: {format_money(principal)} &nbsp;|&nbsp; Lãi: {format_money(interest)}<br>
                            Lãi suất áp dụng: {non_term_rate:.2f}%/năm &nbsp;|&nbsp; Số ngày: {days} ngày
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                st.latex(r"Lãi = Tiền\ gốc \times \frac{Lãi\ suất}{100} \times \frac{Số\ ngày}{365}")
            with colB:
                render_donut_chart(principal, interest)

            st.download_button(
                "⬇️ Tải kết quả (CSV)",
                detail_df.to_csv(index=False).encode("utf-8-sig"),
                file_name="ket_qua_rut_truoc_han.csv",
                mime="text/csv"
            )

        with tab_table:
            st.markdown("##### 📋 Chi tiết dòng tiền")
            render_dataframe_bank_style(
                detail_df,
                currency_cols=["Tiền gốc (VNĐ)", "Tiền lãi (VNĐ)", "Tổng nhận (VNĐ)"],
                date_cols=["Ngày gửi", "Ngày rút"],
                rate_cols=["Lãi suất áp dụng (%/năm)"]
            )

        with tab_compare:
            st.markdown("##### ⚖️ Nên rút trước hạn hay vay cầm cố sổ tiết kiệm?")
            cA, cB = st.columns(2)
            with cA:
                st.markdown(
                    f"""
                    <div class="hero-box negative" style="padding:20px 22px;">
                        <div class="hero-label">🅰️ RÚT TRƯỚC HẠN NGAY BÂY GIỜ</div>
                        <div class="hero-value" style="font-size:24px;">{format_money(value_A_at_maturity)}</div>
                        <div class="hero-detail">
                            Gốc {format_money(principal)} + lãi không kỳ hạn {format_money(interest)}<br>
                            Quy đổi giá trị tại ngày đáo hạn ({maturity_date.strftime('%d/%m/%Y')}),
                            giả định giữ nguyên tiền mặt không sinh lời thêm.
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            with cB:
                st.markdown(
                    f"""
                    <div class="hero-box" style="padding:20px 22px;">
                        <div class="hero-label">🅱️ VAY CẦM CỐ SỔ, GIỮ ĐẾN ĐÁO HẠN</div>
                        <div class="hero-value" style="font-size:24px;">{format_money(value_B_at_maturity)}</div>
                        <div class="hero-detail">
                            Vay {format_money(principal)} @ {loan_rate:.2f}%/năm trong {days_remaining} ngày<br>
                            Chi phí lãi vay: {format_money(loan_cost)} &nbsp;|&nbsp;
                            Lãi có kỳ hạn nhận đủ: {format_money(interest_if_hold_to_maturity)}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            if chenh_lech > 0:
                st.success(
                    f"✅ **Nên VAY CẦM CỐ sổ tiết kiệm** thay vì rút trước hạn. "
                    f"Phương án này có lợi hơn khoảng **{format_money(chenh_lech)}** "
                    f"(tính tại thời điểm đáo hạn), vì lãi suất có kỳ hạn "
                    f"({term_rate:.2f}%/năm) bù đắp được chi phí vay ({loan_rate:.2f}%/năm) "
                    f"trong {days_remaining} ngày còn lại."
                )
            elif chenh_lech < 0:
                st.error(
                    f"⚠️ **Nên RÚT TRƯỚC HẠN**, không nên vay cầm cố. "
                    f"Vay cầm cố sẽ thiệt hơn khoảng **{format_money(-chenh_lech)}** "
                    f"(tính tại thời điểm đáo hạn), vì chi phí lãi vay "
                    f"({loan_rate:.2f}%/năm) cao hơn phần lãi có kỳ hạn được giữ lại."
                )
            else:
                st.info("➖ Hai phương án cho kết quả tương đương nhau.")

            compare_df = pd.DataFrame([
                {"Phương án": "A. Rút trước hạn", "Giá trị tại ngày đáo hạn (VNĐ)": round(value_A_at_maturity)},
                {"Phương án": "B. Vay cầm cố, giữ đến đáo hạn", "Giá trị tại ngày đáo hạn (VNĐ)": round(value_B_at_maturity)},
            ])
            render_dataframe_bank_style(compare_df, currency_cols=["Giá trị tại ngày đáo hạn (VNĐ)"])

            st.caption(
                "⚠️ Đây là so sánh mang tính tham khảo dựa trên lãi đơn theo ngày thực tế, "
                "giả định vay đúng bằng số tiền gốc và trả nợ một lần khi sổ đáo hạn. "
                "Điều kiện vay cầm cố thực tế (hạn mức, phí, thủ tục) có thể khác nhau tùy ngân hàng — "
                "vui lòng liên hệ ngân hàng để có con số chính xác trước khi quyết định."
            )

        with tab_chart:
            timeline = [{"label": "Rút trước hạn", "date": withdrawal_date, "lai_ky": interest}]
            render_growth_chart(principal, timeline)

    # ---------------- RÚT ĐÚNG HẠN ----------------
    elif exact_maturity:
        days = get_days(start_date, maturity_date)

        if interest_method == "💵 Nhận lãi trước":
            interest = simple_interest(principal, term_rate, days)
            total_cash_received = principal + interest
            detail_df = pd.DataFrame([
                {"Mốc": "Ngày gửi (nhận lãi trước)", "Ngày": start_date, "Số tiền (VNĐ)": round(interest)},
                {"Mốc": "Ngày đáo hạn (nhận gốc)", "Ngày": maturity_date, "Số tiền (VNĐ)": round(principal)},
            ])
            timeline = [{"label": "Nhận lãi trước", "date": start_date, "lai_ky": interest}]

        elif interest_method == "📆 Nhận lãi hàng tháng":
            total_interest, rows = monthly_breakdown(principal, term_rate, start_date, maturity_date)
            interest = total_interest
            total_cash_received = principal + total_interest
            detail_df = pd.DataFrame([{
                "Kỳ": r["Kỳ"],
                "Từ ngày": pd.to_datetime(r["Từ ngày"], format="%d/%m/%Y").date(),
                "Đến trước ngày": pd.to_datetime(r["Đến trước ngày"], format="%d/%m/%Y").date(),
                "Số ngày": r["Số ngày"],
                "Tiền lãi (VNĐ)": round(r["Tiền lãi"])
            } for r in rows])
            timeline = [{"label": f"Kỳ {r['Kỳ']}", "date": r["Từ ngày"], "lai_ky": r["Tiền lãi"]} for r in rows]

        else:  # Nhận lãi cuối kỳ
            interest = simple_interest(principal, term_rate, days)
            total_cash_received = principal + interest
            detail_df = pd.DataFrame([{
                "Mốc": "Ngày đáo hạn (nhận gốc + lãi)",
                "Ngày": maturity_date,
                "Tiền gốc (VNĐ)": round(principal),
                "Tiền lãi (VNĐ)": round(interest),
                "Tổng nhận (VNĐ)": round(total_cash_received)
            }])
            timeline = [{"label": "Đáo hạn", "date": maturity_date, "lai_ky": interest}]

        with tab_overview:
            st.markdown('<span class="badge badge-green">🏁 GỬI ĐÚNG KỲ HẠN</span>', unsafe_allow_html=True)

            c1, c2, c3, c4 = st.columns(4)
            with c1: metric_card("Tiền gốc", format_million(principal / 1_000_000), variant="neutral", icon="🏦")
            with c2: metric_card("Số ngày", f"{days} ngày", variant="neutral", icon="🗓️")
            with c3: metric_card("Tiền lãi", format_million(interest / 1_000_000), variant="positive", icon="📈")
            with c4: metric_card("Tổng nhận", format_million(total_cash_received / 1_000_000), variant="positive", icon="💰")

            colA, colB = st.columns([1.3, 1])
            with colA:
                st.markdown(
                    f"""
                    <div class="hero-box">
                        <div class="hero-label">TỔNG DÒNG TIỀN NHẬN ĐƯỢC</div>
                        <div class="hero-value">{format_money(total_cash_received)}</div>
                        <div class="hero-detail">
                            Gốc: {format_money(principal)} &nbsp;|&nbsp; Lãi: {format_money(interest)}<br>
                            Phương thức: {interest_method} &nbsp;|&nbsp; Lãi suất: {term_rate:.2f}%/năm
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            with colB:
                render_donut_chart(principal, interest)

            st.download_button(
                "⬇️ Tải kết quả (CSV)",
                detail_df.to_csv(index=False).encode("utf-8-sig"),
                file_name="ket_qua_dao_han.csv",
                mime="text/csv"
            )

        with tab_table:
            st.markdown("##### 📋 Chi tiết dòng tiền")
            currency_cols = [c for c in detail_df.columns if "VNĐ" in c]
            date_cols = [c for c in detail_df.columns if c in ("Ngày", "Từ ngày", "Đến trước ngày")]
            render_dataframe_bank_style(detail_df, currency_cols=currency_cols, date_cols=date_cols)

        with tab_compare:
            st.info("Khách hàng rút đúng ngày đáo hạn nên không phát sinh so sánh vay cầm cố vs rút trước hạn.")

        with tab_chart:
            render_growth_chart(principal, timeline)

    # ---------------- RÚT SAU ĐÁO HẠN → TÁI TỤC ----------------
    else:
        periods = renewal_periods(principal, term_rate, non_term_rate,
                                   start_date, withdrawal_date, term_months)
        total_interest = sum(p["Tiền lãi"] for p in periods)
        total_cash_received = principal + total_interest
        last_period_full = periods[-1]["Đủ kỳ hạn"] if periods else True

        detail_df = pd.DataFrame([{
            "Kỳ": p["Kỳ"],
            "Ngày bắt đầu": p["Ngày bắt đầu"],
            "Ngày kết thúc": p["Ngày kết thúc"],
            "Số ngày": p["Số ngày"],
            "Lãi suất áp dụng (%/năm)": p["Lãi suất áp dụng"],
            "Tiền lãi (VNĐ)": round(p["Tiền lãi"]),
            "Trạng thái": "Đủ kỳ hạn (tái tục)" if p["Đủ kỳ hạn"] else "Rút giữa kỳ (không kỳ hạn)"
        } for p in periods])

        timeline = [{"label": f"Kỳ {p['Kỳ']}", "date": p["Ngày bắt đầu"], "lai_ky": p["Tiền lãi"]} for p in periods]

        with tab_overview:
            st.markdown('<span class="badge badge-orange">🔄 TỰ ĐỘNG TÁI TỤC</span>', unsafe_allow_html=True)
            if not last_period_full:
                st.info(
                    "ℹ️ Kỳ cuối cùng khách hàng rút **giữa chừng** (chưa tới ngày tái tục kế "
                    "tiếp) nên đoạn này được tính theo **lãi suất không kỳ hạn**."
                )

            c1, c2, c3, c4 = st.columns(4)
            with c1: metric_card("Tiền gốc", format_million(principal / 1_000_000), variant="neutral", icon="🏦")
            with c2: metric_card("Số lần tái tục", f"{max(len(periods) - 1, 0)} lần", variant="neutral", icon="🔄")
            with c3: metric_card("Tổng tiền lãi", format_million(total_interest / 1_000_000), variant="positive", icon="📈")
            with c4: metric_card("Tổng nhận", format_million(total_cash_received / 1_000_000), variant="positive", icon="💰")

            colA, colB = st.columns([1.3, 1])
            with colA:
                st.markdown(
                    f"""
                    <div class="hero-box">
                        <div class="hero-label">TỔNG SỐ TIỀN KHI RÚT NGÀY {withdrawal_date.strftime('%d/%m/%Y')}</div>
                        <div class="hero-value">{format_money(total_cash_received)}</div>
                        <div class="hero-detail">
                            Gốc: {format_money(principal)} &nbsp;|&nbsp; Tổng lãi: {format_money(total_interest)}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            with colB:
                render_donut_chart(principal, total_interest)

            st.download_button(
                "⬇️ Tải lịch sử tái tục (CSV)",
                detail_df.to_csv(index=False).encode("utf-8-sig"),
                file_name="lich_su_tai_tuc.csv",
                mime="text/csv"
            )

        with tab_table:
            st.markdown("##### 📋 Lịch sử tái tục — dòng tiền chi tiết")
            render_dataframe_bank_style(
                detail_df,
                currency_cols=["Tiền lãi (VNĐ)"],
                date_cols=["Ngày bắt đầu", "Ngày kết thúc"],
                rate_cols=["Lãi suất áp dụng (%/năm)"]
            )

        with tab_compare:
            st.info("Trường hợp tái tục tự động không áp dụng so sánh vay cầm cố vs rút trước hạn.")

        with tab_chart:
            render_growth_chart(principal, timeline)

# ============================================================
# HƯỚNG DẪN & CÔNG THỨC
# ============================================================

st.divider()

with st.expander("📖 Hướng dẫn sử dụng"):
    st.markdown("""
    **1. Số tiền gửi** — gõ tự do rồi nhấn Enter, hệ thống tự hiểu:
    `500000000`, `50 triệu`, `1.5 tỷ`, `200k`... Hoặc dùng nút chọn nhanh /
    nút ➕➖ để điều chỉnh.

    **2. Lãi suất** — nhập lãi suất có kỳ hạn và không kỳ hạn (%/năm).

    **3. Kỳ hạn** — chọn từ Không kỳ hạn đến 36 tháng.

    **4. Phương thức nhận lãi** (áp dụng khi gửi đủ kỳ hạn):
    - *Nhận lãi trước*: nhận lãi ngay khi gửi, đáo hạn nhận lại gốc.
    - *Nhận lãi hàng tháng*: lãi được trả theo từng tháng.
    - *Nhận lãi cuối kỳ*: nhận cả gốc và lãi khi đáo hạn.

    **5. Rút trước hạn** — nếu `Ngày rút < Ngày đáo hạn (gần nhất)`, toàn bộ
    thời gian của kỳ đó được tính lại theo lãi suất **không kỳ hạn**, dù
    trước đó chọn phương thức nào.

    **6. Tự động tái tục** — nếu `Ngày rút > Ngày đáo hạn`, hệ thống chia
    thành nhiều kỳ bằng đúng kỳ hạn ban đầu. Nếu kỳ cuối cùng bị rút giữa
    chừng (chưa đủ một kỳ tái tục), đoạn đó cũng được tính theo lãi suất
    không kỳ hạn.

    **7. Các tab kết quả** — Tổng quan (chỉ số + biểu đồ tròn), Bảng dòng
    tiền chi tiết (định dạng như báo cáo ngân hàng), So sánh vay cầm cố vs
    rút trước hạn (chỉ xuất hiện dữ liệu khi rút trước hạn), Biểu đồ tăng
    trưởng (lãi từng kỳ + giá trị luỹ kế).
    """)

with st.expander("🧮 Công thức tính lãi"):
    st.markdown("""
    **Tiền lãi = Tiền gốc × Lãi suất năm × Số ngày / 365**

    **Tổng tiền nhận = Tiền gốc + Tiền lãi**

    - Rút trước hạn (hoặc rút giữa một kỳ tái tục) → dùng lãi suất không kỳ hạn.
    - Đến hạn không rút → tự động tái tục đúng kỳ hạn ban đầu.
    """)

st.divider()
st.caption("🏦 Hệ thống mô phỏng tính tiền gửi tiết kiệm | Streamlit + Plotly | Cơ sở tính lãi 365 ngày/năm")
