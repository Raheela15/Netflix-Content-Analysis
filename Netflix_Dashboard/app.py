
import pandas as pd
import streamlit as st


# 1. PAGE CONFIGURATION

st.set_page_config(
    page_title="Netflix Dashboard",
    page_icon="🎬",
    layout="wide"
)



# 2. DASHBOARD TITLE


st.title("🎬 Netflix Content Analysis Dashboard")

st.write(
    "Explore Netflix content using simple data analysis "
    "and interactive charts."
)

# 3. LOAD THE DATA


file_name = "netflix_cleaned_data.csv"

data = pd.read_csv(file_name)



# 4. BASIC DATA INFORMATION


total_rows = data.shape[0]
total_columns = data.shape[1]



# 5. SIDEBAR


with st.sidebar:

    st.header("🔎 Dashboard Filters")

    st.write("Select the type of content you want to view.")

    content_options = ["All", "Movie", "TV Show"]

    selected_type = st.selectbox(
        "Content Type",
        content_options
    )

    st.markdown("---")

    st.subheader("📊 Dataset Information")

    st.write("Total Rows:", total_rows)
    st.write("Total Columns:", total_columns)

    st.success("Data loaded successfully!")



# 6. FILTER THE DATA


if selected_type == "Movie":

    filtered_data = data[data["type"] == "Movie"]

elif selected_type == "TV Show":

    filtered_data = data[data["type"] == "TV Show"]

else:

    filtered_data = data



# 7. CALCULATE BASIC STATISTICS


total_titles = len(filtered_data)

movie_count = (filtered_data["type"] == "Movie").sum()

tv_show_count = (filtered_data["type"] == "TV Show").sum()



# 8. OVERVIEW METRICS

st.subheader("📊 Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Titles",
    total_titles
)

col2.metric(
    "Movies",
    movie_count
)

col3.metric(
    "TV Shows",
    tv_show_count
)



# 9. CONTENT TYPE ANALYSIS


st.subheader("📌 Content Type Analysis")

content_type = filtered_data["type"]

content_counts = content_type.value_counts()


# Show table

st.write("Content Type Summary")

st.dataframe(
    content_counts,
    use_container_width=True
)


# Show chart

st.write("Content Type Distribution")

st.bar_chart(content_counts)



# 10. RELEASE YEAR ANALYSIS


st.subheader("📅 Content by Release Year")

if "release_year" in filtered_data.columns:

    year_counts = (
        filtered_data["release_year"]
        .value_counts()
        .sort_index()
    )

    st.line_chart(year_counts)

else:

    st.warning("Release year column is not available.")



# 11. COUNTRY ANALYSIS

st.subheader("🌍 Top Countries")

if "country" in filtered_data.columns:

    country_data = filtered_data["country"].dropna()

    country_counts = country_data.value_counts().head(10)

    st.bar_chart(country_counts)

else:

    st.warning("Country column is not available.")



# 12. GENRE ANALYSIS


st.subheader("🎭 Popular Genres")

if "listed_in" in filtered_data.columns:

    genre_data = filtered_data["listed_in"].dropna()

    genre_counts = genre_data.value_counts().head(10)

    st.bar_chart(genre_counts)

else:

    st.warning("Genre column is not available.")



# 13. DATA PREVIEW


st.subheader("📋 Data Preview")

st.write("Here are the first 10 records from the dataset.")

st.dataframe(
    filtered_data.head(10),
    use_container_width=True
)



# 14. KEY INSIGHTS


st.subheader("💡 Key Insights")


if len(data) > 0:

    overall_movie_count = (
        data["type"] == "Movie"
    ).sum()

    overall_tv_count = (
        data["type"] == "TV Show"
    ).sum()


    if overall_movie_count > overall_tv_count:

        st.write(
            "• Movies are more common than TV Shows "
            "in the dataset."
        )

    elif overall_tv_count > overall_movie_count:

        st.write(
            "• TV Shows are more common than Movies "
            "in the dataset."
        )

    else:

        st.write(
            "• Movies and TV Shows have the same count."
        )


    st.write(
        "• The dashboard allows users to filter "
        "content by type."
    )

    st.write(
        "• The release year chart shows how Netflix "
        "content is distributed over the years."
    )

    st.write(
        "• Country and genre charts provide additional "
        "information about the Netflix library."
    )



# 15. FOOTER


st.markdown("---")

st.write(
    "🎬 Netflix Content Analysis | "
    "Created using Python, Pandas and Streamlit"
)
