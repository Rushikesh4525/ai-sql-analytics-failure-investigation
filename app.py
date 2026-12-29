
import streamlit as st
import pandas as pd
import os
import plotly.express as px
import plotly.graph_objects as go

from python.db_connection import create_connection


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AI SQL Analytics | Command Center",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# DARK THEME
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}

[data-testid="stAppViewContainer"] {
    background-color: #0B1120;
}

[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #263247;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #F1F5F9 !important;
}

[data-testid="stSidebar"] .stCaption {
    color: #94A3B8 !important;
}

[data-testid="stMetric"] {
    background-color: #172236;
    border: 1px solid #263750;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #A5B4CC !important;
}

[data-testid="stMetricValue"] {
    color: #F8FAFC !important;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

p, label {
    color: #CBD5E1;
}

.stSelectbox div[data-baseweb="select"] {
    background-color: #172236;
}

.stButton button {
    background-color: #2563EB;
    color: white;
    border-radius: 8px;
    border: none;
}

.stButton button:hover {
    background-color: #1D4ED8;
    color: white;
}

[data-testid="stExpander"] {
    background-color: #172236;
    border: 1px solid #263750;
    border-radius: 10px;
}

hr {
    border-color: #263750;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# DATABASE FUNCTION
# =====================================================

def get_data(query):

    connection = create_connection()

    try:
        return pd.read_sql(query, connection)

    finally:
        connection.close()


# =====================================================
# PLOTLY DARK CHART THEME
# =====================================================

CHART_COLORS = [
    "#3B82F6",
    "#06B6D4",
    "#8B5CF6",
    "#10B981",
    "#F59E0B",
    "#EC4899"
]


def style_chart(fig, height=340):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#111827",
        font=dict(
            family="Arial",
            color="#CBD5E1",
            size=12
        ),
        height=height,
        margin=dict(l=20, r=20, t=45, b=20),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1")
        ),
        hoverlabel=dict(
            bgcolor="#172236",
            font_color="#FFFFFF"
        )
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        color="#94A3B8"
    )

    fig.update_yaxes(
        gridcolor="#263247",
        zeroline=False,
        color="#94A3B8"
    )

    return fig


# =====================================================
# KPI SPARKLINE
# =====================================================

def show_sparkline(data, color="#22C55E"):

    if data is None or len(data) < 2:
        st.caption("Historical trend unavailable")
        return

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=list(range(len(data))),
            y=data,
            mode="lines",
            line=dict(
                color=color,
                width=2.5,
                shape="spline"
            ),
            fill="tozeroy",
            fillcolor="rgba(34,197,94,0.08)",
            hovertemplate="%{y:,.2f}<extra></extra>"
        )
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#172236",
        plot_bgcolor="#172236",
        height=75,
        margin=dict(l=0, r=0, t=5, b=5),
        showlegend=False,
        xaxis=dict(visible=False),
        yaxis=dict(visible=False)
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.markdown(
    "<h2 style='color:#60A5FA !important;'>AI SQL ANALYTICS</h2>",
    unsafe_allow_html=True
)

st.sidebar.caption("BUSINESS INTELLIGENCE PLATFORM")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard Overview",
        "Business Reports",
        "Data Quality",
        "AI Investigations"
    ]
)

st.sidebar.divider()

st.sidebar.markdown(
    "<p style='color:#60A5FA !important; font-weight:600;'>PROJECT STATUS</p>",
    unsafe_allow_html=True
)

st.sidebar.markdown("""
<div style="
    background-color:#123524;
    border:1px solid #16A34A;
    border-radius:8px;
    padding:12px;
    margin-bottom:10px;
    color:#86EFAC;
    font-size:14px;
    font-weight:600;">
    ● MySQL Database Connected
</div>

<div style="
    background-color:#172B4D;
    border:1px solid #3B82F6;
    border-radius:8px;
    padding:12px;
    color:#93C5FD;
    font-size:14px;
    font-weight:600;">
    ● Gemini AI Integration Enabled
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown(
    "<p style='color:#94A3B8 !important;font-size:12px;'>"
    "AI-Powered SQL Analytics System | 2026"
    "</p>",
    unsafe_allow_html=True
)


# =====================================================
# MAIN HEADER
# =====================================================

st.title("Analytics Command Center")

st.caption(
    "Monitor business performance, data reliability "
    "and AI-powered investigations."
)

st.divider()


# =====================================================
# 1. DASHBOARD OVERVIEW
# =====================================================

if page == "Dashboard Overview":

    st.subheader("Business Performance")

    try:

        # KPI DATA

        overview = get_data("""
            SELECT
                (SELECT COUNT(*) FROM customers) AS customers,
                (SELECT COUNT(*) FROM products) AS products,
                (SELECT COUNT(*) FROM orders) AS orders,
                (
                    SELECT COALESCE(SUM(amount), 0)
                    FROM payments
                    WHERE payment_status = 'Successful'
                ) AS revenue
        """)

        customers = int(overview.iloc[0]["customers"])
        products = int(overview.iloc[0]["products"])
        orders = int(overview.iloc[0]["orders"])
        revenue = float(overview.iloc[0]["revenue"])

        # HISTORICAL KPI DATA

        customer_trend = get_data("""
            SELECT
                signup_date AS trend_date,
                COUNT(*) AS total
            FROM customers
            GROUP BY signup_date
            ORDER BY signup_date
        """)

        product_trend = get_data("""
            SELECT
                created_at AS trend_date,
                COUNT(*) AS total
            FROM products
            GROUP BY created_at
            ORDER BY created_at
        """)

        order_trend_kpi = get_data("""
            SELECT
                order_date AS trend_date,
                COUNT(*) AS total
            FROM orders
            GROUP BY order_date
            ORDER BY order_date
        """)

        revenue_trend_kpi = get_data("""
            SELECT
                payment_date AS trend_date,
                SUM(amount) AS total
            FROM payments
            WHERE payment_status = 'Successful'
            GROUP BY payment_date
            ORDER BY payment_date
        """)

        # KPI CARDS

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Customers", f"{customers:,}")
            show_sparkline(customer_trend["total"].tail(10).tolist())

        with col2:
            st.metric("Total Products", f"{products:,}")
            show_sparkline(product_trend["total"].tail(10).tolist())

        with col3:
            st.metric("Total Orders", f"{orders:,}")
            show_sparkline(order_trend_kpi["total"].tail(10).tolist())

        with col4:
            st.metric("Successful Revenue", f"₹{revenue:,.2f}")
            show_sparkline(revenue_trend_kpi["total"].tail(10).tolist())

        st.divider()

        # CHART 1: MONTHLY REVENUE

        st.subheader("Revenue Analytics")

        monthly_revenue = get_data("""
            SELECT
                DATE_FORMAT(payment_date, '%Y-%m') AS month,
                SUM(amount) AS revenue
            FROM payments
            WHERE payment_status = 'Successful'
            GROUP BY DATE_FORMAT(payment_date, '%Y-%m')
            ORDER BY month
        """)

        if not monthly_revenue.empty:

            fig = px.line(
                monthly_revenue,
                x="month",
                y="revenue",
                markers=True,
                title="Monthly Successful Revenue",
                color_discrete_sequence=["#3B82F6"]
            )

            fig.update_traces(
                line=dict(width=3, shape="spline"),
                marker=dict(size=8),
                fill="tozeroy",
                fillcolor="rgba(59,130,246,0.10)"
            )

            fig.update_yaxes(title="Revenue (₹)")
            fig.update_xaxes(title="Month")

            st.plotly_chart(
                style_chart(fig, 380),
                use_container_width=True
            )

        else:
            st.info("No monthly revenue data available.")

        st.divider()

        # CHART 2 AND 3

        left, right = st.columns(2)

        with left:

            st.subheader("Order Status Distribution")

            order_status = get_data("""
                SELECT
                    order_status,
                    COUNT(*) AS total_orders
                FROM orders
                GROUP BY order_status
            """)

            if not order_status.empty:

                fig = px.pie(
                    order_status,
                    names="order_status",
                    values="total_orders",
                    hole=0.65,
                    color_discrete_sequence=CHART_COLORS
                )

                fig.update_traces(
                    textposition="inside",
                    textinfo="percent+label"
                )

                st.plotly_chart(
                    style_chart(fig),
                    use_container_width=True
                )

        with right:

            st.subheader("Payment Method Distribution")

            payment_methods = get_data("""
                SELECT
                    payment_method,
                    COUNT(*) AS total_payments
                FROM payments
                GROUP BY payment_method
            """)

            if not payment_methods.empty:

                fig = px.pie(
                    payment_methods,
                    names="payment_method",
                    values="total_payments",
                    hole=0.65,
                    color_discrete_sequence=CHART_COLORS
                )

                fig.update_traces(
                    textposition="inside",
                    textinfo="percent+label"
                )

                st.plotly_chart(
                    style_chart(fig),
                    use_container_width=True
                )

        st.divider()

        # CHART 4 AND 5

        left, right = st.columns(2)

        with left:

            st.subheader("Revenue by Product Category")

            category_revenue = get_data("""
                SELECT
                    products.category,
                    SUM(order_items.quantity * order_items.unit_price)
                    AS revenue
                FROM order_items
                JOIN products
                    ON order_items.product_id = products.product_id
                GROUP BY products.category
                ORDER BY revenue DESC
            """)

            if not category_revenue.empty:

                fig = px.bar(
                    category_revenue,
                    x="category",
                    y="revenue",
                    color="revenue",
                    color_continuous_scale=["#164E63", "#06B6D4"],
                    title="Category-wise Sales"
                )

                fig.update_layout(
                    coloraxis_showscale=False
                )

                fig.update_yaxes(title="Sales (₹)")
                fig.update_xaxes(title="Category")

                st.plotly_chart(
                    style_chart(fig),
                    use_container_width=True
                )

        with right:

            st.subheader("Top 5 Selling Products")

            top_products = get_data("""
                SELECT
                    products.product_name,
                    SUM(order_items.quantity) AS units_sold
                FROM order_items
                JOIN products
                    ON order_items.product_id = products.product_id
                GROUP BY products.product_id, products.product_name
                ORDER BY units_sold DESC
                LIMIT 5
            """)

            if not top_products.empty:

                fig = px.bar(
                    top_products.sort_values("units_sold"),
                    x="units_sold",
                    y="product_name",
                    orientation="h",
                    color="units_sold",
                    color_continuous_scale=["#164E63", "#06B6D4"],
                    title="Best Performing Products"
                )

                fig.update_layout(
                    coloraxis_showscale=False
                )

                fig.update_xaxes(title="Units Sold")
                fig.update_yaxes(title="Product")

                st.plotly_chart(
                    style_chart(fig),
                    use_container_width=True
                )

        st.divider()

        # CHART 6: DAILY ORDERS

        st.subheader("Daily Order Trend")

        daily_orders = get_data("""
            SELECT
                DATE(order_date) AS order_day,
                COUNT(*) AS total_orders
            FROM orders
            GROUP BY DATE(order_date)
            ORDER BY order_day
        """)

        if not daily_orders.empty:

            fig = px.area(
                daily_orders,
                x="order_day",
                y="total_orders",
                markers=True,
                color_discrete_sequence=["#8B5CF6"],
                title="Orders Over Time"
            )

            fig.update_traces(
                line=dict(width=3),
                fillcolor="rgba(139,92,246,0.15)"
            )

            fig.update_yaxes(title="Number of Orders")
            fig.update_xaxes(title="Date")

            st.plotly_chart(
                style_chart(fig, 350),
                use_container_width=True
            )

        st.divider()

        # RECENT ORDERS

        st.subheader("Recent Orders")

        recent_orders = get_data("""
            SELECT *
            FROM orders
            ORDER BY order_date DESC
            LIMIT 10
        """)

        st.dataframe(
            recent_orders,
            use_container_width=True,
            hide_index=True
        )

    except Exception as error:

        st.error(f"Dashboard Error: {error}")


# =====================================================
# 2. BUSINESS REPORTS
# =====================================================

elif page == "Business Reports":

    st.subheader("SQL Business Intelligence Reports")

    st.caption(
        "Explore the 30 SQL queries generated by the reporting engine."
    )

    reports_folder = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "reports"
    )

    if os.path.isdir(reports_folder):

        report_files = sorted([
            file for file in os.listdir(reports_folder)
            if file.endswith(".csv")
        ])

        st.metric("Available SQL Reports", len(report_files))

        if report_files:

            selected_report = st.selectbox(
                "Choose a business report",
                report_files
            )

            report_path = os.path.join(
                reports_folder,
                selected_report
            )

            report_data = pd.read_csv(report_path)

            st.divider()

            st.subheader(
                selected_report.replace(".csv", "")
                .replace("_", " ").title()
            )

            st.dataframe(
                report_data,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download CSV Report",
                data=report_data.to_csv(index=False),
                file_name=selected_report,
                mime="text/csv"
            )

        else:
            st.warning("No reports found.")

    else:
        st.error("Reports folder not found.")


# =====================================================
# 3. DATA QUALITY
# =====================================================

elif page == "Data Quality":

    st.subheader("Data Quality Monitoring")

    st.caption(
        "Monitor data integrity and identify failed SQL validation checks."
    )

    try:

        data = get_data("""
            SELECT
                dq_id,
                check_name,
                table_name,
                records_checked,
                failed_records,
                dq_status,
                details,
                checked_at
            FROM dq_results
            ORDER BY dq_id DESC
        """)

        total = len(data)
        passed = (data["dq_status"] == "Passed").sum()
        failed = (data["dq_status"] == "Failed").sum()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Checks", total)
        col2.metric("Passed Checks", int(passed))
        col3.metric("Failed Checks", int(failed))

        st.divider()

        left, right = st.columns(2)

        with left:

            st.subheader("Quality Status Distribution")

            status_data = (
                data["dq_status"]
                .value_counts()
                .rename_axis("Status")
                .reset_index(name="Count")
            )

            if not status_data.empty:

                fig = px.pie(
                    status_data,
                    names="Status",
                    values="Count",
                    hole=0.65,
                    color="Status",
                    color_discrete_map={
                        "Passed": "#10B981",
                        "Failed": "#EF4444"
                    }
                )

                fig.update_traces(
                    textposition="inside",
                    textinfo="percent+label"
                )

                st.plotly_chart(
                    style_chart(fig),
                    use_container_width=True
                )

        with right:

            st.subheader("Failed Records by Check")

            failed_data = data[
                data["dq_status"] == "Failed"
            ]

            if not failed_data.empty:

                fig = px.bar(
                    failed_data,
                    x="check_name",
                    y="failed_records",
                    color_discrete_sequence=["#EF4444"]
                )

                fig.update_layout(showlegend=False)

                fig.update_xaxes(title="Quality Check")
                fig.update_yaxes(title="Failed Records")

                st.plotly_chart(
                    style_chart(fig),
                    use_container_width=True
                )

            else:
                st.success("No failed checks found.")

        st.divider()

        st.subheader("Complete Data Quality History")

        st.dataframe(
            data,
            use_container_width=True,
            hide_index=True
        )

    except Exception as error:

        st.error(f"Data Quality Error: {error}")


# =====================================================
# 4. AI INVESTIGATIONS
# =====================================================

elif page == "AI Investigations":

    st.subheader("AI Failure Investigation Center")

    st.caption(
        "Gemini-powered root cause analysis and corrective recommendations."
    )

    try:

        investigations = get_data("""
            SELECT
                investigation_id,
                dq_id,
                error_type,
                error_description,
                ai_explanation,
                suggested_action,
                investigation_status,
                created_at
            FROM ai_investigations
            ORDER BY investigation_id DESC
        """)

        total = len(investigations)

        pending = (
            investigations["investigation_status"] == "Pending"
        ).sum()

        reviewed = (
            investigations["investigation_status"] == "Reviewed"
        ).sum()

        resolved = (
            investigations["investigation_status"] == "Resolved"
        ).sum()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Investigations", total)
        col2.metric("Pending", int(pending))
        col3.metric("Resolved", int(resolved))

        st.divider()

        left, right = st.columns(2)

        with left:

            st.subheader("Investigation Status")

            status_counts = (
                investigations["investigation_status"]
                .value_counts()
                .rename_axis("Status")
                .reset_index(name="Count")
            )

            if not status_counts.empty:

                fig = px.pie(
                    status_counts,
                    names="Status",
                    values="Count",
                    hole=0.65,
                    color_discrete_sequence=CHART_COLORS
                )

                fig.update_traces(
                    textposition="inside",
                    textinfo="percent+label"
                )

                st.plotly_chart(
                    style_chart(fig),
                    use_container_width=True
                )

        with right:

            st.subheader("Most Common Failure Types")

            failure_types = (
                investigations["error_type"]
                .value_counts()
                .reset_index()
            )

            failure_types.columns = [
                "Failure Type",
                "Count"
            ]

            if not failure_types.empty:

                fig = px.bar(
                    failure_types,
                    x="Count",
                    y="Failure Type",
                    orientation="h",
                    color="Count",
                    color_continuous_scale=["#164E63", "#06B6D4"]
                )

                fig.update_layout(
                    coloraxis_showscale=False
                )

                st.plotly_chart(
                    style_chart(fig),
                    use_container_width=True
                )

        st.divider()

        st.subheader("Investigation Records")

        if not investigations.empty:

            st.dataframe(
                investigations,
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            st.subheader("Detailed AI Analysis")

            for _, row in investigations.iterrows():

                with st.expander(
                    f"Investigation #{row['investigation_id']} | {row['error_type']}"
                ):

                    st.markdown("**Error Description**")
                    st.write(row["error_description"])

                    st.markdown("**AI Root Cause & Business Impact**")
                    st.write(row["ai_explanation"])

                    st.markdown("**Suggested Corrective Action**")
                    st.write(row["suggested_action"])

                    st.caption(
                        f"Investigation Status: "
                        f"{row['investigation_status']}"
                    )

        else:
            st.info("No AI investigations available.")

    except Exception as error:

        st.error(f"AI Investigation Error: {error}")


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "AI-Powered SQL Analytics System | "
    "Built with MySQL, Python, Pandas, Plotly, Streamlit and Gemini AI"
)
