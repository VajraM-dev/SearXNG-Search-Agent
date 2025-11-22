from string import Template

def load_prompt_template():
    prompt_location = "src/prompts/system_prompt.md"

    with open(prompt_location) as f:
            template = Template(f.read())

    return template.substitute()