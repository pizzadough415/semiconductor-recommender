import streamlit as st

# ── 페이지 설정 ──────────────────────────────────────────────
st.set_page_config(
    page_title="전력반도체 소재 추천 AI",
    page_icon="⚡",
    layout="centered"
)

# ── 스타일 ───────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@300;400;500;600&display=swap');
  html, body, [class*="css"] { font-family: 'IBM Plex Sans KR', sans-serif; }
  .main { background: #f8f9fb; }
  h1 { font-size: 1.6rem !important; font-weight: 600 !important; letter-spacing: -0.02em; }
  .result-box { padding: 1.5rem; border-radius: 12px; margin-top: 1rem; }
  .prop-row { display: flex; justify-content: space-between; padding: 6px 0;
              border-bottom: 1px solid rgba(0,0,0,0.06); font-size: 0.9rem; }
  .prop-row:last-child { border-bottom: none; }
  .badge { display: inline-block; padding: 4px 14px; border-radius: 20px;
           font-weight: 600; font-size: 1rem; margin-bottom: 8px; }
</style>
""", unsafe_allow_html=True)

# ── 소재 데이터 ──────────────────────────────────────────────
MATERIALS = {
    "Si": {
        "name": "Silicon (실리콘)",
        "color": "#e8f4fd",
        "badge_color": "#1a6fa8",
        "props": {
            "최대 동작 온도": "150°C",
            "내전압": "~1,200V",
            "스위칭 속도": "중간",
            "기술 성숙도": "매우 높음 ✓",
            "비용": "낮음 💰",
        },
        "use_cases": "가전제품, 저전압 컨버터, 일반 산업용",
    },
    "SiC": {
        "name": "Silicon Carbide (실리콘 카바이드)",
        "color": "#eafaf1",
        "badge_color": "#1a7a4a",
        "props": {
            "최대 동작 온도": "600°C",
            "내전압": "~15,000V",
            "스위칭 속도": "빠름",
            "기술 성숙도": "높음 ✓",
            "비용": "중간",
        },
        "use_cases": "전기차(EV), 태양광 인버터, 철도, 산업용 모터",
    },
    "GaN": {
        "name": "Gallium Nitride (갈륨 나이트라이드)",
        "color": "#f3eeff",
        "badge_color": "#5a3ea8",
        "props": {
            "최대 동작 온도": "300°C",
            "내전압": "~1,700V",
            "스위칭 속도": "매우 빠름 ⚡",
            "기술 성숙도": "중간",
            "비용": "중-높음",
        },
        "use_cases": "5G 통신, 레이더, 고주파 전원, 급속충전기",
    },
    "Ga2O3": {
        "name": "Gallium Oxide (갈륨 산화물)",
        "color": "#fff4e8",
        "badge_color": "#b05a10",
        "props": {
            "최대 동작 온도": "연구 진행 중",
            "내전압": "~8,000V (이론치)",
            "스위칭 속도": "빠름",
            "기술 성숙도": "초기 연구 단계",
            "비용": "높음",
        },
        "use_cases": "우주·방사선 환경, 미래형 초고압 소자",
    },
}

# ── 추천 로직 ────────────────────────────────────────────────
def recommend(high_temp, high_volt, high_speed, extreme):
    if extreme:
        return (
            "Ga2O3",
            "우주·방사선·극한환경에서는 **Ga₂O₃**가 강한 방사선 내성과 "
            "초광대역갭(4.8 eV)으로 가장 유리합니다. 아직 연구 단계이지만 "
            "극한조건에서의 잠재력이 가장 높습니다.",
            "SiC도 내방사선성이 우수해 현재 우주용으로 실용화되어 있습니다.",
        )
    if high_temp and high_volt and high_speed:
        return (
            "SiC",
            "고온·고전압·고속 스위칭 세 조건을 모두 충족하는 최적 소재입니다. "
            "SiC는 넓은 밴드갭(3.26 eV)으로 고온에서도 안정적이고, "
            "높은 절연파괴전압과 빠른 스위칭 특성을 동시에 제공합니다.",
            "GaN은 더 고속이지만 고전압 측면에서 SiC에 비해 제한이 있습니다.",
        )
    if not high_temp and not high_volt and high_speed:
        return (
            "GaN",
            "GaN은 전자 이동도가 매우 높아 초고속 스위칭에 최적입니다. "
            "상대적으로 낮은 온도·전압 환경에서 가장 효율적인 선택입니다.",
            "SiC도 빠른 스위칭을 지원하며, 전압 요구가 높아지면 고려할 수 있습니다.",
        )
    if high_temp and high_volt:
        return (
            "SiC",
            "고온·고전압 환경에서 SiC의 강점이 가장 잘 발휘됩니다. "
            "산업용 인버터, 철도, EV 파워트레인 등에 이미 널리 사용됩니다.",
            "스위칭 속도가 중요하지 않다면 Si IGBT(1,200V 이하)도 비용 면에서 경쟁력 있습니다.",
        )
    if high_volt and not high_temp:
        return (
            "SiC",
            "고전압이 핵심 요건일 때 SiC는 Si 대비 10배 높은 절연파괴전계를 제공합니다. "
            "온도·속도 부담이 없어 비교적 안정적으로 운용 가능합니다.",
            "요구 전압이 1,200V 이하이고 비용이 중요하다면 Si IGBT도 고려 가능합니다.",
        )
    if not high_temp and not high_volt and not high_speed:
        return (
            "Si",
            "특별한 극한 조건이 없다면 수십 년간 검증된 Si가 가장 경제적이고 "
            "신뢰성 높은 선택입니다. 공급망이 풍부하고 설계 노하우도 가장 잘 갖춰져 있습니다.",
            "향후 효율 개선이 필요해지면 SiC 또는 GaN으로의 전환을 고려해 보세요.",
        )
    if high_temp and high_speed:
        return (
            "SiC",
            "고온·고속 조건의 조합에서는 SiC가 열 안정성과 스위칭 속도를 "
            "균형 있게 제공합니다. GaN보다 내열성이 뛰어나 고온 환경에서 더 안전합니다.",
            "GaN-on-SiC 복합 구조도 검토할 수 있습니다.",
        )
    # fallback
    return (
        "SiC",
        "SiC는 고온, 고전압, 고속 스위칭을 모두 커버할 수 있는 범용 고성능 소재로, "
        "제시된 조건에서 가장 안정적인 선택입니다.",
        "구체적인 사양이 확정되면 소재를 더 정밀하게 좁힐 수 있습니다.",
    )

# ── UI ───────────────────────────────────────────────────────
st.markdown("## ⚡ 전력반도체 소재 추천 AI")
st.markdown("아래 4가지 조건을 선택하면 **Si / SiC / GaN / Ga₂O₃** 중 최적 소재를 추천해 드립니다.")
st.divider()

col1, col2 = st.columns(2)

with col1:
    high_temp  = st.radio("🌡️ 고온 환경인가요? (150°C 이상)", ["아니오", "예"], horizontal=True) == "예"
    high_speed = st.radio("⚡ 고속 스위칭이 필요한가요? (수십 kHz 이상)", ["아니오", "예"], horizontal=True) == "예"

with col2:
    high_volt  = st.radio("🔋 고전압이 필요한가요? (600V 이상)", ["아니오", "예"], horizontal=True) == "예"
    extreme    = st.radio("🚀 우주 / 극한환경인가요?", ["아니오", "예"], horizontal=True) == "예"

st.divider()

if st.button("🔍 소재 추천받기", use_container_width=True, type="primary"):
    mat_key, reason, also = recommend(high_temp, high_volt, high_speed, extreme)
    mat = MATERIALS[mat_key]

    st.markdown(f"""
    <div class="result-box" style="background:{mat['color']}; border:1.5px solid {mat['badge_color']}30;">
      <span class="badge" style="background:{mat['badge_color']}22; color:{mat['badge_color']};">{mat_key}</span>
      <h3 style="margin:0 0 4px; font-size:1.2rem;">{mat['name']}</h3>
      <p style="font-size:0.85rem; color:#555; margin:0 0 1rem;">✅ 추천 소재</p>
    """, unsafe_allow_html=True)

    st.markdown("**주요 특성**")
    for k, v in mat["props"].items():
        st.markdown(f"""
        <div class="prop-row"><span style="color:#666;">{k}</span><strong>{v}</strong></div>
        """, unsafe_allow_html=True)

    st.markdown(f"</div>", unsafe_allow_html=True)

    st.info(f"💡 **추천 이유:** {reason}")
    st.caption(f"🔄 함께 고려할 소재: {also}")
    st.caption(f"📌 주요 적용 분야: {mat['use_cases']}")