# import  streamlit as st

# st.title("cold Email Generation")
# url_input = st.text_input("Enter a URL", value = "https://careers.nike.com/software-engineer/job/R-82625")
# submit_button = st.button('Submit')


# if submit_button:
#     st.code("Hello Hiring Manager UY", language='markdown')


import streamlit as st
from langchain_community.document_loaders import WebBaseLoader

from chains import Chain
from portfolio import Portfolio
from utils import clean_text


def create_streamlit_app(llm, portfolio, clean_text):
    st.title("📧 Cold Mail Generator")
    url_input = st.text_input("Enter a URL:", value="https://careers.nike.com/software-engineer/job/R-82625")
    submit_button = st.button("Submit")

    if submit_button:
        try:
            loader = WebBaseLoader([url_input])#scrap webdata
            data = clean_text(loader.load().pop().page_content)#gather required data using WebBaseLoader package
            portfolio.load_portfolio()#Adding my_portfolio data to chromadatabase
            jobs = llm.extract_jobs(data)#Extract  `role`, `experience`, `skills` and `description` from  data
            for job in jobs:
                skills = job.get('skills', [])# get only skills from JSON object containing `role`, `experience`, `skills` and `description`
                links = portfolio.query_links(skills)#get links for these skills
                email = llm.write_mail(job, links)
                st.code(email, language='markdown')
        except Exception as e:
            st.error(f"An Error Occurred: {e}")


if __name__ == "__main__":
    chain = Chain()
    portfolio = Portfolio()
    st.set_page_config(layout="wide", page_title="Cold Email Generator", page_icon="📧")
    create_streamlit_app(chain, portfolio, clean_text)

