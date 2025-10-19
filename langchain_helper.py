import os
from dotenv import load_dotenv
from langchain_openai               import OpenAI
from langchain_core.prompts         import PromptTemplate
from langchain_core.output_parsers  import StrOutputParser
from langchain_core.runnables       import RunnableSequence

# Load environment variables from .env file
load_dotenv()
llm = OpenAI(temperature=0.7)

def generate_app_name_and_activities(app_description):
    # create prompt template
    output_parser = StrOutputParser()
    # Chain 1: App Name
    prompt_template_name = PromptTemplate(
        input_variables=['app_description'],
        template="Suggest a unique and catchy name for an app that focuses on {app_description}."
    )

    # Create chain using pipe operator
    chain_app = prompt_template_name | llm | output_parser

    # Chain 2: Activities
    prompt_template_activity = PromptTemplate(
        input_variables=["app_name"],
        template="Suggest list of activities for {app_name}. Return it as a comma-separated list."
    )
    
    chain_activities = prompt_template_activity | llm | output_parser


    # Execute first chain to get app name
    app_name = chain_app.invoke({'app_description': app_description})
    
    # Execute second chain to get activities using the app name
    activities = chain_activities.invoke({'app_name': app_name})
    
    response = {
        'app_name': app_name,
        'activities': activities
    }
    
    return response

if __name__ == "__main__":
    print(generate_app_name_and_activities("foot health and wellness"))