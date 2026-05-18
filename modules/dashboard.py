import streamlit as st
from utils.database import get_connection

def render_dashboard():
    st.markdown("<h1 class='gradient-text'>Enterprise Dashboard</h1>", unsafe_allow_html=True)
    st.write("Welcome to your centralized AI command center.")

    # KPI Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("<div class='glass-card'><h4 style='color: #06B6D4;'>Total Uploads</h4><h2>12</h2></div>", unsafe_allow_html=True)
    with col2:
        st.markdown("<div class='glass-card'><h4 style='color: #8B5CF6;'>AI Queries</h4><h2>48</h2></div>", unsafe_allow_html=True)
    with col3:
        st.markdown("<div class='glass-card'><h4 style='color: #3B82F6;'>Reports Generated</h4><h2>5</h2></div>", unsafe_allow_html=True)
    with col4:
        st.markdown("<div class='glass-card'><h4 style='color: #10B981;'>System Health</h4><h2>100%</h2></div>", unsafe_allow_html=True)

    st.markdown("### Recent Activities")
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT role, timestamp FROM chat_history WHERE user_id=? ORDER BY timestamp DESC LIMIT 5",
            (st.session_state["user_id"],),
        )
        rows = cursor.fetchall()
        columns = [description[0] for description in cursor.description] if cursor.description else []
        if rows:
            records = [dict(zip(columns, row)) for row in rows]
            st.dataframe(records, use_container_width=True)
        else:
            st.info("No recent activities found.")
    except Exception:
        st.info("No recent activities found.")
    finally:
        conn.close()
