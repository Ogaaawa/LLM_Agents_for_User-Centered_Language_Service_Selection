import utils

class KnowledgeBase:
    """
    Manages knowledge source data, such as service information and few-shot examples.
    This class is responsible for loading data and providing it in a formatted
    manner for use in prompts.
    """
    def __init__(self, service_filepath: str, shot_example_filepath: str):
        """
        Constructor. Loads the data files.

        Args:
            service_filepath (str): Path to the JSON file containing service information.
            shot_example_filepath (str): Path to the JSON file containing few-shot examples.
        """
        self.service_info_data = utils.load_json(service_filepath)
        self.shot_example_data = utils.load_json(shot_example_filepath)

    def get_formatted_service_info(self) -> str:
        """
        Formats the service information for the prompt.
        
        Note: This method assumes the keys in the service JSON data are in English
        (e.g., 'service_name', 'format', 'privacy', 'accuracy', 'responsiveness').

        Returns:
            str: A formatted string of service information.
        """
        info = []
        for category, services in self.service_info_data.items():
            info.append(f"[{category}]")
            for s in services:
                # Safely access 'cost' and 'safety' as they may not exist in all services.
                cost_info = f", Cost: {s.get('cost', 'N/A')}" if 'cost' in s else ""
                safety_info = f", Safety: {s.get('safety', 'N/A')}" if 'safety' in s else ""
                line = (f"- {s.get('service_name', 'N/A')} (Format: {s.get('format', 'N/A')}, "
                        f"Privacy: {s.get('privacy', 'N/A')}, Accuracy: {s.get('accuracy', 'N/A')}, "
                        f"Responsiveness: {s.get('responsiveness', 'N/A')}{cost_info}{safety_info})")
                info.append(line)
        return "\n".join(info)

    def get_formatted_shot_info(self) -> str:
        """
        Formats the few-shot examples for the prompt.

        Note: This method assumes the keys in the few-shot example JSON data are in English
        (e.g., 'user_request', 'evaluation_axis', 'selection_reason', 'selected_services').

        Returns:
            str: A formatted string of few-shot examples.
        """
        info = []
        for shot in self.shot_example_data:
            user_request = shot.get("user_request", "N/A")
            evaluation_axis = shot.get("evaluation_axis", "N/A")
            selection_reason = shot.get("selection_reason", "N/A")
            selected_services = ", ".join(shot.get("selected_services", []))
            info.append(
                f"- User Request: {user_request}\n"
                f"  Evaluation Axis: {evaluation_axis}\n"
                f"  Selection Reason: {selection_reason}\n"
                f"  Selected Services: {selected_services}"
            )
        return "\n".join(info)
