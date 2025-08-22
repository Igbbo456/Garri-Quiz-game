import streamlit as st
import random
import time
from dataclasses import dataclass
from typing import List, Dict, Any
import json

@dataclass
class Question:
    question: str
    options: List[str]
    correct_answer: int  # Index of correct answer
    explanation: str
    difficulty: str  # "Easy", "Medium", "Hard"
    category: str

class GarriQuiz:
    def __init__(self):
        self.questions = self.load_questions()
        self.total_score = 0
        self.current_question = 0
        self.answered_questions = []
        self.time_limit = 30  # seconds per question
        self.streak = 0
        self.best_streak = 0
        
    def load_questions(self) -> List[Question]:
        """Load all quiz questions about Garri"""
        questions = [
            Question(
                question="What is the main ingredient used to make Garri?",
                options=["Rice", "Cassava", "Yam", "Plantain"],
                correct_answer=1,
                explanation="Garri is made from cassava tubers, which are peeled, grated, fermented, and processed into granules.",
                difficulty="Easy",
                category="Basic Knowledge"
            ),
            Question(
                question="Which countries are most famous for Garri production and consumption?",
                options=["Kenya and Tanzania", "Nigeria and Ghana", "South Africa and Botswana", "Egypt and Morocco"],
                correct_answer=1,
                explanation="Nigeria and Ghana are the primary producers and consumers of Garri in West Africa.",
                difficulty="Easy",
                category="Geography"
            ),
            Question(
                question="What does 'soaking garri' typically mean?",
                options=["Washing it with soap", "Adding cold water and sugar/milk", "Cooking it like rice", "Fermenting it longer"],
                correct_answer=1,
                explanation="Soaking garri means adding cold water, sugar, milk, or groundnuts to eat it as a refreshing meal or snack.",
                difficulty="Easy",
                category="Preparation"
            ),
            Question(
                question="What is 'Eba' in relation to Garri?",
                options=["A type of garri", "Hot water mixed with garri", "Fermented garri", "Garri with palm oil"],
                correct_answer=1,
                explanation="Eba is made by mixing garri with hot water to form a thick, stretchy consistency, often eaten with soups.",
                difficulty="Medium",
                category="Preparation"
            ),
            Question(
                question="How long does the fermentation process typically take when making Garri?",
                options=["1-2 hours", "1-2 days", "3-5 days", "1-2 weeks"],
                correct_answer=2,
                explanation="Cassava is typically fermented for 3-5 days to remove toxins and develop the characteristic sour taste.",
                difficulty="Medium",
                category="Production"
            ),
            Question(
                question="What is the main reason cassava is fermented before making Garri?",
                options=["To improve taste only", "To remove cyanide compounds", "To change the color", "To make it softer"],
                correct_answer=1,
                explanation="Fermentation is crucial to remove harmful cyanide compounds naturally present in cassava.",
                difficulty="Medium",
                category="Health & Safety"
            ),
            Question(
                question="Which of these is NOT a common way to eat Garri?",
                options=["With cold water and sugar", "As Eba with soup", "Deep-fried like chips", "Mixed with milk and groundnuts"],
                correct_answer=2,
                explanation="Garri is not typically deep-fried. It's eaten soaked, as Eba, or mixed with various ingredients.",
                difficulty="Medium",
                category="Preparation"
            ),
            Question(
                question="What nutritional benefit does Garri primarily provide?",
                options=["High protein content", "Rich in vitamin C", "Carbohydrates for energy", "High iron content"],
                correct_answer=2,
                explanation="Garri is primarily a carbohydrate-rich food, providing energy, though it's low in protein and some vitamins.",
                difficulty="Easy",
                category="Nutrition"
            ),
            Question(
                question="What is 'Yellow Garri' colored with?",
                options=["Yellow dye", "Palm oil", "Turmeric", "Corn flour"],
                correct_answer=1,
                explanation="Yellow garri gets its color from palm oil added during the roasting process.",
                difficulty="Medium",
                category="Production"
            ),
            Question(
                question="In Nigerian culture, what does the phrase 'Garri no get enemy' mean?",
                options=["Garri is peaceful food", "Garri has no competitors", "Garri is always available and affordable", "Garri brings people together"],
                correct_answer=2,
                explanation="This popular saying means Garri is a reliable, affordable food that's always there when you need it.",
                difficulty="Hard",
                category="Culture"
            ),
            Question(
                question="What is the approximate shelf life of properly stored Garri?",
                options=["1-2 weeks", "1-2 months", "6-12 months", "2-3 years"],
                correct_answer=2,
                explanation="When properly dried and stored in airtight containers, Garri can last 6-12 months.",
                difficulty="Medium",
                category="Storage"
            ),
            Question(
                question="Which cooking method is used in the final stage of Garri production?",
                options=["Boiling", "Steaming", "Roasting/Frying", "Baking"],
                correct_answer=2,
                explanation="After fermentation and pressing, the cassava mash is roasted/fried in large pans to create the final granules.",
                difficulty="Medium",
                category="Production"
            ),
            Question(
                question="What is 'Garri Ijebu' known for?",
                options=["Being very sweet", "Having a very sour taste", "Being white in color", "Being very expensive"],
                correct_answer=1,
                explanation="Garri Ijebu, from Ogun State Nigeria, is famous for its distinctively sour taste due to extended fermentation.",
                difficulty="Hard",
                category="Regional Varieties"
            ),
            Question(
                question="Which tool is traditionally used for grating cassava in Garri production?",
                options=["Mortar and pestle", "Sharp knife", "Metal grater", "Wooden spoon"],
                correct_answer=2,
                explanation="A metal grater or grading machine is used to grate the cassava tubers into fine pieces.",
                difficulty="Medium",
                category="Production"
            ),
            Question(
                question="What happens if Garri is not properly dried during production?",
                options=["It becomes sweeter", "It can develop mold", "It changes color", "It becomes harder"],
                correct_answer=1,
                explanation="Inadequate drying can lead to mold growth and spoilage due to residual moisture.",
                difficulty="Medium",
                category="Production"
            )
        ]
        return questions
    
    def get_random_questions(self, count: int = 10) -> List[Question]:
        """Get random questions for the quiz"""
        return random.sample(self.questions, min(count, len(self.questions)))
    
    def calculate_score(self, time_taken: float, difficulty: str) -> int:
        """Calculate score based on time and difficulty"""
        base_score = {"Easy": 10, "Medium": 15, "Hard": 20}[difficulty]
        time_bonus = max(0, int((self.time_limit - time_taken) / 2))
        return base_score + time_bonus
    
    def get_performance_message(self, score: int, total_possible: int) -> str:
        """Get performance message based on score"""
        percentage = (score / total_possible) * 100
        
        if percentage >= 90:
            return "🏆 Garri Expert! You know your stuff!"
        elif percentage >= 75:
            return "🥇 Garri Enthusiast! Great knowledge!"
        elif percentage >= 60:
            return "🥈 Good job! You know quite a bit about Garri!"
        elif percentage >= 40:
            return "🥉 Not bad! Keep learning about Garri!"
        else:
            return "📚 Time to learn more about Garri! Keep trying!"

def initialize_quiz():
    """Initialize quiz state"""
    if 'quiz' not in st.session_state:
        st.session_state.quiz = GarriQuiz()
        st.session_state.quiz_questions = st.session_state.quiz.get_random_questions()
        st.session_state.current_q = 0
        st.session_state.score = 0
        st.session_state.answers = []
        st.session_state.quiz_started = False
        st.session_state.quiz_finished = False
        st.session_state.start_time = None
        st.session_state.question_start_time = None

def main():
    st.set_page_config(
        page_title="Garri Quiz Game",
        page_icon="🥥",
        layout="wide"
    )
    
    # Custom CSS for better styling
    st.markdown("""
    <style>
    .quiz-title {
        text-align: center;
        color: #2E8B57;
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    .score-display {
        background: linear-gradient(90deg, #FF6B6B, #4ECDC4);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        color: white;
        font-size: 1.2rem;
        font-weight: bold;
    }
    .question-box {
        background: #f0f8f0;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #2E8B57;
        margin: 1rem 0;
    }
    .option-button {
        width: 100%;
        margin: 0.3rem 0;
        padding: 0.8rem;
        border: 2px solid #2E8B57;
        border-radius: 5px;
        background: white;
        cursor: pointer;
        transition: all 0.3s;
    }
    .option-button:hover {
        background: #2E8B57;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Initialize quiz
    initialize_quiz()
    
    # Header
    st.markdown('<h1 class="quiz-title">🥥 Garri Quiz Challenge 🥥</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar with info
    with st.sidebar:
        st.header("📊 Quiz Info")
        st.info(f"**Total Questions:** {len(st.session_state.quiz_questions)}")
        st.info(f"**Current Score:** {st.session_state.score}")
        st.info(f"**Question:** {st.session_state.current_q + 1}/{len(st.session_state.quiz_questions)}")
        
        if st.session_state.quiz_started and not st.session_state.quiz_finished:
            # Timer
            if st.session_state.question_start_time:
                elapsed = time.time() - st.session_state.question_start_time
                remaining = max(0, st.session_state.quiz.time_limit - elapsed)
                st.error(f"⏰ Time Left: {remaining:.1f}s")
                
                if remaining <= 0:
                    st.session_state.current_q += 1
                    st.session_state.answers.append(None)  # No answer given
                    st.session_state.question_start_time = time.time()
                    st.rerun()
        
        st.markdown("---")
        st.markdown("### 🥥 About Garri")
        st.markdown("""
        Garri is a popular West African food made from cassava tubers. 
        It's a staple food enjoyed across Nigeria, Ghana, and other African countries.
        Test your knowledge about this amazing food!
        """)
    
    # Main game area
    if not st.session_state.quiz_started:
        # Welcome screen
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("### Welcome to the Garri Quiz! 🎉")
            st.markdown("Test your knowledge about Garri - the beloved West African staple food!")
            
            st.markdown("#### 📋 Quiz Rules:")
            st.markdown("""
            - **10 Questions** about Garri
            - **30 seconds** per question
            - **Points** based on difficulty and speed
            - Learn interesting facts along the way!
            """)
            
            difficulty_level = st.selectbox(
                "Choose Difficulty Level:",
                ["Mixed", "Easy Only", "Medium Only", "Hard Only"]
            )
            
            if st.button("🚀 Start Quiz", use_container_width=True):
                # Filter questions by difficulty if selected
                if difficulty_level != "Mixed":
                    difficulty = difficulty_level.replace(" Only", "")
                    filtered_questions = [q for q in st.session_state.quiz.questions if q.difficulty == difficulty]
                    if len(filtered_questions) >= 10:
                        st.session_state.quiz_questions = random.sample(filtered_questions, 10)
                
                st.session_state.quiz_started = True
                st.session_state.start_time = time.time()
                st.session_state.question_start_time = time.time()
                st.rerun()
    
    elif not st.session_state.quiz_finished:
        # Quiz in progress
        if st.session_state.current_q < len(st.session_state.quiz_questions):
            current_question = st.session_state.quiz_questions[st.session_state.current_q]
            
            # Progress bar
            progress = (st.session_state.current_q) / len(st.session_state.quiz_questions)
            st.progress(progress)
            
            # Question display
            st.markdown(f"""
            <div class="question-box">
                <h3>Question {st.session_state.current_q + 1}</h3>
                <h4>{current_question.question}</h4>
                <p><strong>Category:</strong> {current_question.category} | <strong>Difficulty:</strong> {current_question.difficulty}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Answer options
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button(f"A) {current_question.options[0]}", key="opt_0", use_container_width=True):
                    answer_time = time.time() - st.session_state.question_start_time
                    st.session_state.answers.append((0, answer_time))
                    if 0 == current_question.correct_answer:
                        score = st.session_state.quiz.calculate_score(answer_time, current_question.difficulty)
                        st.session_state.score += score
                        st.session_state.quiz.streak += 1
                        st.success(f"✅ Correct! +{score} points")
                    else:
                        st.session_state.quiz.streak = 0
                        st.error("❌ Wrong answer!")
                    
                    time.sleep(1)
                    st.session_state.current_q += 1
                    st.session_state.question_start_time = time.time()
                    st.rerun()
                
                if st.button(f"C) {current_question.options[2]}", key="opt_2", use_container_width=True):
                    answer_time = time.time() - st.session_state.question_start_time
                    st.session_state.answers.append((2, answer_time))
                    if 2 == current_question.correct_answer:
                        score = st.session_state.quiz.calculate_score(answer_time, current_question.difficulty)
                        st.session_state.score += score
                        st.session_state.quiz.streak += 1
                        st.success(f"✅ Correct! +{score} points")
                    else:
                        st.session_state.quiz.streak = 0
                        st.error("❌ Wrong answer!")
                    
                    time.sleep(1)
                    st.session_state.current_q += 1
                    st.session_state.question_start_time = time.time()
                    st.rerun()
            
            with col2:
                if st.button(f"B) {current_question.options[1]}", key="opt_1", use_container_width=True):
                    answer_time = time.time() - st.session_state.question_start_time
                    st.session_state.answers.append((1, answer_time))
                    if 1 == current_question.correct_answer:
                        score = st.session_state.quiz.calculate_score(answer_time, current_question.difficulty)
                        st.session_state.score += score
                        st.session_state.quiz.streak += 1
                        st.success(f"✅ Correct! +{score} points")
                    else:
                        st.session_state.quiz.streak = 0
                        st.error("❌ Wrong answer!")
                    
                    time.sleep(1)
                    st.session_state.current_q += 1
                    st.session_state.question_start_time = time.time()
                    st.rerun()
                
                if st.button(f"D) {current_question.options[3]}", key="opt_3", use_container_width=True):
                    answer_time = time.time() - st.session_state.question_start_time
                    st.session_state.answers.append((3, answer_time))
                    if 3 == current_question.correct_answer:
                        score = st.session_state.quiz.calculate_score(answer_time, current_question.difficulty)
                        st.session_state.score += score
                        st.session_state.quiz.streak += 1
                        st.success(f"✅ Correct! +{score} points")
                    else:
                        st.session_state.quiz.streak = 0
                        st.error("❌ Wrong answer!")
                    
                    time.sleep(1)
                    st.session_state.current_q += 1
                    st.session_state.question_start_time = time.time()
                    st.rerun()
        
        else:
            # Quiz finished
            st.session_state.quiz_finished = True
            st.rerun()
    
    else:
        # Results screen
        total_time = time.time() - st.session_state.start_time
        correct_answers = 0
        
        # Calculate results
        for i, answer_data in enumerate(st.session_state.answers):
            if answer_data and answer_data[0] == st.session_state.quiz_questions[i].correct_answer:
                correct_answers += 1
        
        # Display results
        st.markdown("## 🎉 Quiz Complete! 🎉")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📊 Final Score", st.session_state.score)
        with col2:
            st.metric("✅ Correct Answers", f"{correct_answers}/{len(st.session_state.quiz_questions)}")
        with col3:
            st.metric("⏱️ Total Time", f"{total_time:.1f}s")
        
        # Performance message
        max_possible_score = sum(20 for q in st.session_state.quiz_questions)  # Max score per question
        performance_msg = st.session_state.quiz.get_performance_message(st.session_state.score, max_possible_score)
        st.markdown(f"### {performance_msg}")
        
        # Review answers
        st.markdown("### 📝 Review Your Answers")
        for i, question in enumerate(st.session_state.quiz_questions):
            with st.expander(f"Question {i+1}: {question.question}"):
                if i < len(st.session_state.answers) and st.session_state.answers[i]:
                    user_answer_idx, answer_time = st.session_state.answers[i]
                    user_answer = question.options[user_answer_idx]
                    correct_answer = question.options[question.correct_answer]
                    
                    if user_answer_idx == question.correct_answer:
                        st.success(f"✅ Your answer: {user_answer} (Correct!)")
                    else:
                        st.error(f"❌ Your answer: {user_answer}")
                        st.info(f"✅ Correct answer: {correct_answer}")
                    
                    st.write(f"**Explanation:** {question.explanation}")
                    st.write(f"**Time taken:** {answer_time:.1f} seconds")
                else:
                    st.warning("⏰ Time's up - No answer given")
                    st.info(f"✅ Correct answer: {question.options[question.correct_answer]}")
                    st.write(f"**Explanation:** {question.explanation}")
        
        # Play again button
        if st.button("🎮 Play Again", use_container_width=True):
            # Reset quiz state
            for key in list(st.session_state.keys()):
                if key.startswith(('quiz', 'current_q', 'score', 'answers', 'start')):
                    del st.session_state[key]
            st.rerun()

if __name__ == "__main__":
    main()