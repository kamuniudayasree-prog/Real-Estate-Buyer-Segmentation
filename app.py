import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Real Estate Buyer Intelligence",
    page_icon="🏡",
    layout="wide"
)


# -----------------------------------
# LOAD DATASET
# -----------------------------------

@st.cache_data
def load_data():

    file_path = Path(__file__).parent / "demo_real_estate_buyer_segments.csv"

    return pd.read_csv(file_path)


try:
    df = load_data()

except FileNotFoundError:
    st.error("Dataset not found. Please check your CSV file.")
    st.stop()


numeric_columns = [
    'average_age',
    'satisfaction_score',
    'total_properties',
    'total_investment',
    'average_property_price',
    'average_area'
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors='coerce')


# -----------------------------------
# DASHBOARD TITLE
# -----------------------------------

st.title("🏡 Real Estate Buyer Segmentation")

st.subheader(
    "Investment Profiling & Market Intelligence Dashboard"
)

st.markdown(
    "Analyze customer segments, purchasing patterns "
    "and geographical investment trends."
)

st.divider()


# -----------------------------------
# SIDEBAR FILTERS
# -----------------------------------

st.sidebar.title("🔍 Dashboard Filters")

countries = sorted(df['country'].dropna().unique().tolist())

regions = sorted(df['region'].dropna().unique().tolist())

client_types = sorted(df['client_type'].dropna().unique().tolist())

purposes = sorted(
    df['acquisition_purpose'].dropna().unique().tolist()
)

segments = sorted(
    df['Buyer_Segment'].dropna().unique().tolist()
)


selected_country = st.sidebar.multiselect(
    "Select Country",
    countries,
    default=countries
)

selected_region = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)

selected_client = st.sidebar.multiselect(
    "Select Client Type",
    client_types,
    default=client_types
)

selected_purpose = st.sidebar.multiselect(
    "Acquisition Purpose",
    purposes,
    default=purposes
)

selected_segment = st.sidebar.multiselect(
    "Buyer Segment",
    segments,
    default=segments
)


# -----------------------------------
# APPLY FILTERS
# -----------------------------------

filtered_df = df[
    (df['country'].isin(selected_country)) &
    (df['region'].isin(selected_region)) &
    (df['client_type'].isin(selected_client)) &
    (df['acquisition_purpose'].isin(selected_purpose)) &
    (df['Buyer_Segment'].isin(selected_segment))
].copy()


# -----------------------------------
# DASHBOARD MODULES
# -----------------------------------

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Buyer Overview",
    "💰 Investor Behaviour",
    "🌍 Geographic Analysis",
    "👥 Segment Insights"
])


if filtered_df.empty:

    st.warning("No customers found for the selected filters.")

else:

    # ===================================
    # TAB 1: BUYER SEGMENTATION OVERVIEW
    # ===================================

    with tab1:

        st.header("Buyer Segmentation Overview")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Total Customers",
                f"{len(filtered_df):,}"
            )

        with col2:
            st.metric(
                "Buyer Segments",
                filtered_df['Buyer_Segment'].nunique()
            )

        with col3:
            st.metric(
                "Total Recorded Purchase Value",
                f"${filtered_df['total_investment'].sum():,.0f}"
            )

        with col4:
            st.metric(
                "Average Property Price",
                f"${filtered_df['average_property_price'].mean():,.0f}"
            )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Buyer Segment Distribution")

            segment_counts = (
                filtered_df['Buyer_Segment']
                .value_counts()
                .reset_index()
            )

            segment_counts.columns = [
                'Buyer_Segment',
                'Customer_Count'
            ]

            fig = px.pie(
                segment_counts,
                names='Buyer_Segment',
                values='Customer_Count',
                hole=0.4,
                title='Customer Distribution by Segment'
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            st.subheader("Average Investment")

            investment_data = (
                filtered_df.groupby('Buyer_Segment')
                ['total_investment']
                .mean()
                .reset_index()
            )

            fig = px.bar(
                investment_data,
                x='Buyer_Segment',
                y='total_investment',
                color='Buyer_Segment',
                title='Average Purchase Value by Segment'
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader("Average Property Price")

        price_data = (
            filtered_df.groupby('Buyer_Segment')
            ['average_property_price']
            .mean()
            .reset_index()
        )

        fig = px.bar(
            price_data,
            x='Buyer_Segment',
            y='average_property_price',
            color='Buyer_Segment',
            title='Average Property Price by Buyer Segment'
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


    # ===================================
    # TAB 2: INVESTOR BEHAVIOUR
    # ===================================

    with tab2:

        st.header("Investor Behaviour Analysis")

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Acquisition Purpose")

            fig = px.histogram(
                filtered_df,
                x='Buyer_Segment',
                color='acquisition_purpose',
                barmode='group',
                title='Home vs Investment Buyers'
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            st.subheader("Client Type Analysis")

            fig = px.histogram(
                filtered_df,
                x='Buyer_Segment',
                color='client_type',
                barmode='group',
                title='Individual vs Company Buyers'
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.divider()

        st.subheader("Loan Application Behaviour")

        fig = px.histogram(
            filtered_df,
            x='Buyer_Segment',
            color='loan_applied',
            barmode='group',
            title='Loan Application Across Buyer Segments'
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Average Properties Purchased")

            property_data = (
                filtered_df.groupby('Buyer_Segment')
                ['total_properties']
                .mean()
                .reset_index()
            )

            fig = px.bar(
                property_data,
                x='Buyer_Segment',
                y='total_properties',
                color='Buyer_Segment',
                title='Average Properties per Customer'
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            st.subheader("Customer Satisfaction")

            satisfaction_data = (
                filtered_df.groupby('Buyer_Segment')
                ['satisfaction_score']
                .mean()
                .reset_index()
            )

            fig = px.bar(
                satisfaction_data,
                x='Buyer_Segment',
                y='satisfaction_score',
                color='Buyer_Segment',
                title='Average Satisfaction Score'
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


    # ===================================
    # TAB 3: GEOGRAPHIC BUYER ANALYSIS
    # ===================================

    with tab3:

        st.header("Geographic Buyer Analysis")

        st.subheader("Top 10 Countries")

        top_countries = (
            filtered_df['country']
            .value_counts()
            .head(10)
            .index
        )

        country_data = (
            filtered_df[
                filtered_df['country'].isin(top_countries)
            ]
            .groupby(['country', 'Buyer_Segment'])
            .size()
            .reset_index(name='Customer_Count')
        )

        fig = px.bar(
            country_data,
            x='country',
            y='Customer_Count',
            color='Buyer_Segment',
            barmode='group',
            title='Country-wise Buyer Segmentation'
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.divider()

        st.subheader("Top 10 Regions")

        top_regions = (
            filtered_df['region']
            .value_counts()
            .head(10)
            .index
        )

        region_data = (
            filtered_df[
                filtered_df['region'].isin(top_regions)
            ]
            .groupby(['region', 'Buyer_Segment'])
            .size()
            .reset_index(name='Customer_Count')
        )

        fig = px.bar(
            region_data,
            x='region',
            y='Customer_Count',
            color='Buyer_Segment',
            barmode='group',
            title='Region-wise Buyer Segmentation'
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


    # ===================================
    # TAB 4: BUYER SEGMENT INSIGHTS
    # ===================================

    with tab4:

        st.header("Buyer Segment Insights")

        st.subheader("Customer Segment Profiles")

        profile = filtered_df.groupby(
            'Buyer_Segment'
        ).agg(

            customer_count=('client_id', 'count'),

            average_age=('average_age', 'mean'),

            satisfaction_score=('satisfaction_score', 'mean'),

            average_properties=('total_properties', 'mean'),

            average_purchase_value=('total_investment', 'mean'),

            average_property_price=('average_property_price', 'mean'),

            average_area=('average_area', 'mean')

        ).round(2)

        st.dataframe(
            profile,
            use_container_width=True
        )

        st.divider()

        st.subheader("Buyer Segment Comparison")

        profile_plot = profile.reset_index()

        fig = px.scatter(
            profile_plot,
            x='average_property_price',
            y='average_purchase_value',
            size='customer_count',
            color='Buyer_Segment',
            hover_name='Buyer_Segment',
            title='Property Price vs Average Purchase Value',
            labels={
                'average_property_price': 'Average Property Price ($)',
                'average_purchase_value': 'Average Purchase Value ($)'
            }
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.divider()

        st.subheader("Customer Data")

        st.dataframe(
            filtered_df,
            use_container_width=True
        )

        csv_data = filtered_df.to_csv(index=False).encode('utf-8')

        st.download_button(
            label="📥 Download Filtered Customer Data",
            data=csv_data,
            file_name="filtered_buyer_segments.csv",
            mime="text/csv"
        )


# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.caption(
    "Real Estate Buyer Segmentation & Investment Profiling | "
    "Machine Learning Based Market Intelligence"
)