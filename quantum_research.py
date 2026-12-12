from datetime import datetime


class QuantumResearch:

    def __init__(self):
        self.projects = []

    def create_project(self, title, question, hypothesis):

        if not title.strip():
            return False, "Project title is required."

        if not question.strip():
            return False, "Research question is required."

        project = {
            "title": title,
            "question": question,
            "hypothesis": hypothesis,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "status": "In Progress"
        }

        self.projects.append(project)

        return True, project

    def get_projects(self):
        return self.projects

    def update_status(self, title, status):

        allowed_statuses = [
            "In Progress",
            "Completed",
            "Paused"
        ]

        if status not in allowed_statuses:
            return False

        for project in self.projects:
            if project["title"] == title:
                project["status"] = status
                return True

        return False

    def delete_project(self, title):

        for project in self.projects:
            if project["title"] == title:
                self.projects.remove(project)
                return True

        return False

    def search_projects(self, keyword):

        keyword = keyword.lower()

        return [
            project for project in self.projects
            if keyword in project["title"].lower()
            or keyword in project["question"].lower()
        ]


research_manager = QuantumResearch()
