
import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post


st.set_page_config(
    page_title="AI Engineer Post Generator",
    page_icon="AI",
    layout="wide"
)


def load_css():
    st.markdown("""
    <style>

    .stApp {
        background-color: #FFFFFF;
    }

    .block-container {
        padding-top: 2rem;
        max-width: 1100px;
    }

    .main-header {
        background-color: #104474;
        padding: 35px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 30px;
    }

    .main-header h1 {
        color: #FFFFFF;
        font-size: 34px;
        font-weight: bold;
    }

    .main-header p {
        color: #FFFFFF;
        font-size: 16px;
    }

    .section-title {
        color: #104474;
        font-size: 23px;
        font-weight: bold;
        margin-bottom: 15px;
    }

    label {
        color: #104474 !important;
        font-weight: 600 !important;
    }

    div.stButton > button {
        background-color: #FFC708;
        color: #104474;
        border: none;
        border-radius: 10px;
        padding: 12px;
        font-size: 17px;
        font-weight: bold;
    }

    div.stButton > button:hover {
        background-color: #E6B400;
        color: #104474;
    }

    .post-card {
        background-color: #FFFFFF;
        border: 2px solid #FFC708;
        border-radius: 15px;
        padding: 25px;
        margin-top: 15px;
        color: #104474;
        line-height: 1.8;
        white-space: pre-wrap;
    }

    </style>
    """, unsafe_allow_html=True)


length_options = ["Short", "Medium", "Long"]
language_options = ["English", "Hinglish"]


def main():

    load_css()

    st.markdown("""
        <div class="main-header">
            <h1>AI Engineer LinkedIn Post Generator</h1>
            <p>
                Generate professional LinkedIn posts using
                Generative AI, LangChain and Groq LLM.
            </p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Customize Your LinkedIn Post</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Select your preferred AI topic, post length and language."
    )

    fs = FewShotPosts()
    tags = fs.get_tags()

    if not tags:
        st.warning("No topics found. Please check your dataset.")
        return

    col1, col2, col3 = st.columns(3)

    with col1:
        selected_tag = st.selectbox(
            "Select AI Topic",
            options=tags
        )

    with col2:
        selected_length = st.selectbox(
            "Select Post Length",
            options=length_options
        )

    with col3:
        selected_language = st.selectbox(
            "Select Language",
            options=language_options
        )

    st.markdown("---")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        generate_button = st.button(
            "Generate LinkedIn Post",
            use_container_width=True
        )

    if generate_button:

        with st.spinner("Generating your LinkedIn post..."):

            try:
                post = generate_post(
                    selected_length,
                    selected_language,
                    selected_tag
                )

                st.success("Your post has been generated!")

                st.markdown(
                    '<div class="section-title">Generated LinkedIn Post</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    '<div class="post-card"></div>',
                    unsafe_allow_html=True
                )

                st.text(post)

                st.download_button(
                    "Download Your Post",
                    data=post,
                    file_name="ai_engineer_linkedin_post.txt",
                    mime="text/plain",
                    use_container_width=True
                )

            except Exception as e:
                st.error(f"Error generating post: {str(e)}")


if __name__ == "__main__":
    main()
