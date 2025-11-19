from string import Template

def load_prompt_template(prompt_location: str = "web_search_agent"):
    
    prompt_dict = {
        "web_search_agent": "src/general_search.md",
        "research_assistant": "src/research.md"
    }

    with open(prompt_dict[prompt_location]) as f:
            template = Template(f.read())

    return template.substitute()