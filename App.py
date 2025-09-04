import streamlit as st

# Title of the app
st.title("My First Streamlit App")

# Write some text
st.write("Welcome to my first Streamlit app!")

# Add a slider
number = st.slider("Pick a number", 0, 100)

# Display the result
st.write(f"You selected: {number}")
import streamlit as st
import pandas as pd

# Create a sample DataFrame
data = pd.DataFrame({
    'Category': ['A', 'B', 'C', 'D'],
    'Values': [10, 23, 45, 15]
})

# Title
st.title("Simple Data Dashboard")

# Write text and display DataFrame
st.write("Here’s the sample data:")
st.dataframe(data)
import streamlit as st
import pandas as pd
import plotly.express as px

# Create a sample DataFrame
data = pd.DataFrame({
    'Category': ['A', 'B', 'C', 'D'],
    'Values': [10, 23, 45, 15]
})

# Title
st.title("Simple Data Dashboard")

# Write text and display DataFrame
st.write("Here’s the sample data:")
st.dataframe(data)

# Create a bar plot using Plotly
fig = px.bar(data, x='Category', y='Values', title='Category Values', labels={'Category':'Category', 'Values':'Values'})

# Display the plot in Streamlit
st.plotly_chart(fig)
import streamlit as st
import pandas as pd
import plotly.express as px

# Title
st.title("Simple Data Dashboard")

# Add sliders for each category with default values
value_a = st.slider("Value for Category A", 0, 100, 47)
value_b = st.slider("Value for Category B", 0, 100, 41)
value_c = st.slider("Value for Category C", 0, 100, 64)
value_d = st.slider("Value for Category D", 0, 100, 50)

# Update the DataFrame based on user input
updated_data = pd.DataFrame({
    'Category': ['A', 'B', 'C', 'D'],
    'Values': [value_a, value_b, value_c, value_d]
})

# Update the plot based on user input using Plotly
fig = px.bar(updated_data, x='Category', y='Values', title='Updated Category Values',
             labels={'Category': 'Category', 'Values': 'Values'})

# Display the Plotly chart in Streamlit
st.plotly_chart(fig)
import streamlit as st

# Sidebar for navigation
page = st.sidebar.selectbox("Select a Page", ["Home", "Data Dashboard", "About"])

# Display different pages based on selection
if page == "Home":
    st.title("Welcome to the Home Page")
    st.write("This is the home page of your multi-page app.")

elif page == "Data Dashboard":
    st.title("Data Dashboard")
    st.write("Here’s where your data visualizations and dashboards will go.")

elif page == "About":
    st.title("About")
    st.write("This is an example of a multi-page Streamlit app.")

import streamlit as st
import pandas as pd
import plotly.express as px

# Set page title and icon
st.set_page_config(page_title="Iris Dataset Explorer", page_icon="🌸")
# Sidebar navigation
page = st.sidebar.selectbox("Select a Page", ["Home", "Data Overview", "Exploratory Data Analysis", "Extras"])
df = pd.read_csv('C:/Users/adubo/Documents/Coding Temple/M7_ML_Regression/M8-Applied-Iris-Breast-Cancer/data/iris.csv')
# Home Page
if page == "Home":
    st.title("📊 Iris Dataset Explorer")
    st.subheader("Welcome to our Iris dataset explorer app!")
    st.write("""
        This app provides an interactive platform to explore the famous Iris dataset.
        You can visualize the distribution of data, explore relationships between features, and even make predictions on new data!
        Use the sidebar to navigate through the sections.
    """)
    st.image('https://bouqs.com/blog/wp-content/uploads/2021/11/iris-flower-meaning-and-symbolism.jpg>', caption="The Iris Flower")
# Data Overview
elif page == "Data Overview":
    st.title("🔢 Data Overview")

    st.subheader("About the Data")
    st.write("""
        The Iris dataset is one of the most famous datasets in the literature of machine learning and data analysis.
        It contains 150 samples of iris flowers from three different species (Iris-setosa, Iris-versicolor, Iris-virginica).
        For each flower, the dataset includes the length and width of the sepals and petals.
    """)
    st.image('<https://s3.amazonaws.com/assets.datacamp.com/blog_assets/Machine+Learning+R/iris-machinelearning.png>', caption="Iris Dataset")

    # Dataset Display
    st.subheader("Quick Glance at the Data")
    if st.checkbox("Show DataFrame"):
        st.dataframe(df)

    # Shape of Dataset
    if st.checkbox("Show Shape of Data"):
        st.write(f"The dataset contains {df.shape[0]} rows and {df.shape[1]} columns.")
 # Exploratory Data Analysis (EDA)
elif page == "Exploratory Data Analysis":
    st.title("📊 Exploratory Data Analysis (EDA)")

    st.subheader("Select the type of visualization you'd like to explore:")
eda_type = st.multiselect("Visualization Options", ['Histograms', 'Box Plots', 'Scatterplots', 'Count Plots'])
# Identify numerical and categorical columns
num_cols = df.select_dtypes(include='number').columns.tolist()
obj_cols = df.select_dtypes(include='object').columns.tolist()

if 'Histograms' in eda_type:
    st.subheader("Histograms - Visualizing Numerical Distributions")
    h_selected_col = st.selectbox("Select a numerical column for the histogram:", num_cols)
    if h_selected_col:
        chart_title = f"Distribution of {h_selected_col.title().replace('_', ' ')}"
        if st.checkbox("Show by Species"):
            st.plotly_chart(px.histogram(df, x=h_selected_col, color='species', title=chart_title, barmode='overlay'))
        else:
            st.plotly_chart(px.histogram(df, x=h_selected_col, title=chart_title))

if 'Box Plots' in eda_type:
    st.subheader("Box Plots - Visualizing Numerical Distributions")
    b_selected_col = st.selectbox("Select a numerical column for the box plot:", num_cols)
    if b_selected_col:
        chart_title = f"Distribution of {b_selected_col.title().replace('_', ' ')}"
        st.plotly_chart(px.box(df, x='species', y=b_selected_col, title=chart_title, color='species'))

if 'Scatterplots' in eda_type:
    st.subheader("Scatterplots - Visualizing Relationships")
    selected_col_x = st.selectbox("Select x-axis variable:", num_cols)
    selected_col_y = st.selectbox("Select y-axis variable:", num_cols)
    if selected_col_x and selected_col_y:
        chart_title = f"{selected_col_x.title().replace('_', ' ')} vs. {selected_col_y.title().replace('_', ' ')}"
        st.plotly_chart(px.scatter(df, x=selected_col_x, y=selected_col_y, color='species', title=chart_title))

if 'Count Plots' in eda_type:
    st.subheader("Count Plots - Visualizing Categorical Distributions")
    selected_col = st.selectbox("Select a categorical variable:", obj_cols)
    if selected_col:
        chart_title = f'Distribution of {selected_col.title()}'
        st.plotly_chart(px.histogram(df, x=selected_col, color='species', title=chart_title))
# Extras Page
st.title("Adding Columns")

col1, col2, col3 = st.columns(3)

with col1:
    st.header("A cat")
    st.image("<https://static.streamlit.io/examples/cat.jpg>")

with col2:
    st.header("A dog")
    st.image("<https://static.streamlit.io/examples/dog.jpg>")

with col3:
    st.header("An owl")
    st.image("<https://static.streamlit.io/examples/owl.jpg>")

st.title("Adding Tabs")

tab1, tab2, tab3 = st.tabs(["First Tab", "Second Tab", "Third Tab"])

with tab1:
    st.write("Place whatever you want here! This is the first tab!")

with tab2:
    st.write("This is tab 2!")
    st.image("<https://static.streamlit.io/examples/owl.jpg>")

with tab3:
    st.write("The best for last")
    if st.button("Click me for a surprise!"):
        st.balloons()

st.title("Adding a Container")

container = st.container(border=True)
container.write("This is inside the container")
st.write("This is outside the container")

# Now insert some more in the container
container.write("This is inside too")
st.divider()
