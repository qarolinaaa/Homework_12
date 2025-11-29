class HiringSystem:
    def check_application(self, application):
        return application.get("valid", False)

    def filter_candidates(self, candidates):
        return [c for c in candidates if c["score"] >= 70]

    def conduct_interview(self, candidate):
        return candidate["hr_passed"] and candidate["tech_passed"]

    def hire(self, candidate):
        print(f"{candidate['name']} нанят и добавлен в базу.")

system = HiringSystem()

application = {"valid": True}
candidates = [
    {"name": "Ivan", "score": 85, "hr_passed": True, "tech_passed": True},
    {"name": "Anna", "score": 60, "hr_passed": True, "tech_passed": False},
]

if system.check_application(application):
    suitable = system.filter_candidates(candidates)
    for c in suitable:
        if system.conduct_interview(c):
            system.hire(c)
