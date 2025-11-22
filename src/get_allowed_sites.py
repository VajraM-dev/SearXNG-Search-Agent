import json

def get_allowed_sites(search_type: str) -> list[str]:
    """Retrieve allowed sites for a given search type."""
    with open("src/websites/allowed_sites.json") as f:
        allowed_sites_dict = json.load(f)
    
    return allowed_sites_dict.get(search_type, [])