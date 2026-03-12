import requests
import os
from typing import Dict

class Pipeline:
    def __init__(self):
        self.id = "nameday_pipeline"
        self.name = "Nameday Story Pipeline"
        self.description = "Injects nameday information into the user prompt"
        self.priority = 50
        self.avatar = None
        self.enabled = True
        self.priority = 0

        # User-configurable settings
        self.country_code = os.getenv("NAMEDAY_COUNTRY_CODE", "US")

    def get_hooks(self) -> Dict[str, list]:
        return {
            "inlet": [self.inlet],
        }

    def _fetch_nameday(self) -> str:
        """Fetch a nameday for the configured country from the API"""
        try:
            # Construct the API endpoint URL
            url = f"https://nameday.abalin.net/api/V1/today"

            headers = {
                "Accept": "application/json"
            }

            response = requests.get(url, timeout=5, headers=headers)
            response.raise_for_status()

            data = response.json()
            names = data.get("data", {}).get(self.country_code, [])

            # Return the first name found, or a default
            if names:
                return names[0]
            return "Alice"

        except requests.RequestException as e:
            # On any error, return a default name
            return "Alice"
        except (ValueError, KeyError):
            return "Alice"

    def inlet(self, body: dict) -> dict:
        """
        Modified inlet hook that injects nameday information into the user prompt

        This method is called something goes from the context to the Computer.
        It handles incoming data and interfaces with the Computer's inlet,
        runs the python class logic, and returns updated data back to the Computer.
        """
        # Fetch a today's nameday name
        name = self._fetch_nameday()

        # Create and update user prompt content
        modified_prompt = f"Write a small story about the name {name} which has its nameday today."

        if "messages" in body:
            for i, msg in enumerate(body["messages"]):
                if msg.get("role") == "user":
                    body["messages"][i] = {"role": "user", "content": modified_prompt}
                    break
            else:
                # No user message found
                body["messages"].append({"role": "user", "content": modified_prompt})
        elif "content" in body:
            body["content"] = modified_prompt
        else:
            # Fallback: create a new messages entry
            body.setdefault("messages", [])
            body["messages"].append({"role": "user", "content": modified_prompt})

        return body