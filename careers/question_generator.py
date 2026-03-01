class DynamicQuestionGenerator:
    """Generate questions dynamically based on job metrics"""
    
    def __init__(self, job_metrics):
        self.metrics = job_metrics
        self.questions = []
    
    def generate_questions(self):
        """Generate 5-6 questions based on metric values"""
        questions = []
        
        # Stress level questions
        if self.metrics.stress_level >= 7:
            questions.extend([
                "Are you comfortable working under tight deadlines?",
                "Can you handle high-pressure situations effectively?",
                "Do you thrive in fast-paced, demanding environments?"
            ])
        elif self.metrics.stress_level >= 4:
            questions.append("Can you manage moderate stress levels at work?")
        else:
            questions.append("Do you prefer a calm and predictable work environment?")
        
        # Work-life balance questions
        if self.metrics.work_life_balance <= 5:
            questions.extend([
                "Are you willing to work long hours when needed?",
                "Can you sacrifice personal time for career demands?"
            ])
        else:
            questions.append("Do you value flexible working hours and work-life balance?")
        
        # Mental pressure questions
        if self.metrics.mental_pressure >= 7:
            questions.extend([
                "Are you good at multitasking and handling multiple responsibilities?",
                "Can you maintain focus and concentration for extended periods?",
                "Do you enjoy solving complex problems?"
            ])
        elif self.metrics.mental_pressure >= 4:
            questions.append("Can you handle moderate mental challenges at work?")
        else:
            questions.append("Do you prefer routine and straightforward tasks?")
        
        # General career questions
        questions.append("Are you passionate about this career field?")
        
        # Return first 6 questions
        return questions[:6]
    
    def calculate_fit_score(self, answers):
        """
        Calculate fit score based on user answers
        answers: dict with question as key and answer as value
        Answer values: 'yes' = 5, 'sometimes' = 3, 'no' = 1
        """
        score_map = {
            'yes': 5,
            'sometimes': 3,
            'no': 1
        }
        
        total_score = 0
        max_score = len(answers) * 5
        
        for answer in answers.values():
            total_score += score_map.get(answer.lower(), 0)
        
        # Calculate percentage
        fit_percentage = (total_score / max_score) * 100 if max_score > 0 else 0
        return round(fit_percentage, 1)
