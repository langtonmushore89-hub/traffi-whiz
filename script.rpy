# The script of the game goes in this file.

init python:
    import random
    
    class RoadSignsGame:
        def __init__(self):
            self.road_signs = {
                "Stop": {
                    "description": "A red octagonal sign with white letters",
                    "rules": "Come to a complete stop and yield to all traffic",
                    "level": "easy"
                },
                "Yield": {
                    "description": "A red and white triangular sign",
                    "rules": "Slow down and yield to traffic on the intersecting road",
                    "level": "easy"
                },
                "Speed Limit": {
                    "description": "A white rectangular sign with black numbers",
                    "rules": "Do not exceed the posted speed limit",
                    "level": "easy"
                },
                "No Parking": {
                    "description": "A blue sign with a red circle and diagonal line",
                    "rules": "Parking is prohibited in this area",
                    "level": "easy"
                },
                "One Way": {
                    "description": "A white rectangular sign with a black arrow",
                    "rules": "Traffic flows only in the direction of the arrow",
                    "level": "easy"
                },
                "No U-Turn": {
                    "description": "A white square sign with a red circle and U-turn symbol",
                    "rules": "Making a U-turn is prohibited",
                    "level": "difficult"
                },
                "Railroad Crossing": {
                    "description": "A round yellow sign with a black X and letters RR",
                    "rules": "Be prepared to stop if a train is approaching",
                    "level": "difficult"
                },
                "School Zone": {
                    "description": "A pentagon-shaped yellow sign with two figures",
                    "rules": "Reduce speed and watch for children during specified hours",
                    "level": "difficult"
                },
                "Divided Highway": {
                    "description": "A diamond-shaped yellow sign with a divided road symbol",
                    "rules": "The road ahead is divided by a median or barrier",
                    "level": "difficult"
                },
                "Slippery When Wet": {
                    "description": "A diamond-shaped yellow sign with a car and wavy lines",
                    "rules": "Road surface becomes slippery when wet, reduce speed",
                    "level": "difficult"
                }
            }
            
            self.score = 0
            self.questions_asked = 0
            self.current_question = 1
            self.difficulty = "easy"
            self.question_count = 5
            self.questions = []
        
        def get_questions_for_level(self, difficulty, count):
            if difficulty == "mixed":
                available_signs = list(self.road_signs.keys())
            else:
                available_signs = [sign for sign, info in self.road_signs.items() 
                                  if info["level"] == difficulty]
            
            count = min(count, len(available_signs))
            return random.sample(available_signs, count)
        
        def start_new_game(self, difficulty, question_count):
            self.score = 0
            self.questions_asked = 0
            self.current_question = 1
            self.difficulty = difficulty
            self.question_count = question_count
            self.questions = self.get_questions_for_level(difficulty, question_count)
        
        def get_current_question(self):
            if self.current_question > len(self.questions):
                return None
            return self.questions[self.current_question - 1]
        
        def get_question_info(self, sign):
            return self.road_signs[sign]
        
        def get_answer_options(self, sign):
            info = self.road_signs[sign]
            correct_answer = info["rules"]
            
            other_signs = [s for s in self.road_signs.keys() if s != sign]
            incorrect_answers = [self.road_signs[s]["rules"] for s in random.sample(other_signs, 3)]
            
            all_answers = [correct_answer] + incorrect_answers
            random.shuffle(all_answers)
            
            return all_answers, all_answers.index(correct_answer)
        
        def check_answer(self, selected_index, correct_index):
            self.questions_asked += 1
            if selected_index == correct_index:
                self.score += 1
                return True
            return False
        
        def next_question(self):
            self.current_question += 1
        
        def get_results(self):
            percentage = (self.score / self.questions_asked) * 100 if self.questions_asked > 0 else 0
            
            if percentage == 100:
                return "Perfect score! You're a road signs expert!", "🏆"
            elif percentage >= 90:
                return "Excellent! You know your road signs very well!", "⭐"
            elif percentage >= 80:
                return "Very good! Solid knowledge of road signs.", "👍"
            elif percentage >= 70:
                return "Good job! You have decent road sign knowledge.", "💪"
            elif percentage >= 60:
                return "Not bad, but you could use some more practice.", "📚"
            elif percentage >= 50:
                return "You passed, but barely. Time to study!", "⚠️"
            else:
                return "You might want to review the road signs handbook.", "🚨"

# Initialize the game object
init:
    $ game = RoadSignsGame()
    image common_sign = "pedestrian_crossing_sign.png"

# Define global variables
default selected_difficulty = "easy"
default selected_count = 5

# Define Images

# Game starts here
label start:
    jump main_menu

label main_menu:
    show common_sign at center with fade
    with fade
    
    centered "🚗 Welcome to Road Signs Quiz Game! 🚗"
    
    menu:
        "Start Game":
            jump difficulty_selection
        "How to Play":
            jump how_to_play
        "Exit":
            jump end_game

label how_to_play:
    show common_sign at center with fade    
    """
    How to Play Road Signs Quiz Game:
    
    • Test your knowledge of road signs and their rules
    • Choose from Easy, Difficult, or Mixed difficulty levels
    • Select how many questions you want to answer
    • Read the road sign description and choose the correct meaning
    • Earn points for correct answers
    • Learn important road safety information!
    
    Remember: Knowing road signs saves lives!
    """
    
    menu:
        "Return to Main Menu":
            jump main_menu

label difficulty_selection:
    show common_sign at top with fade    
   
    "Please select the difficulty level:"

    hide common_sign

    menu:
        
        "Easy - Basic road signs every driver should know":
            $ selected_difficulty = "easy"
        "Difficult - Advanced and less common road signs":
            $ selected_difficulty = "difficult"
        "Mixed - Combination of easy and difficult signs":
            $ selected_difficulty = "mixed"
    
    jump question_count_selection

label question_count_selection:

    show common_sign at center with fade
    
    "How many questions would you like?"

    hide common_sign

    menu:
        "3 questions":
            $ selected_count = 3
        "5 questions":
            $ selected_count = 5
        "10 questions":
            $ selected_count = 10
    
    # Start the game with selected settings
    $ game.start_new_game(selected_difficulty, selected_count)
    jump game_loop

label game_loop:
    show common_sign at top with fade
    
    $ current_sign = game.get_current_question()
    
    if current_sign is None:
        jump show_results
    
    $ sign_info = game.get_question_info(current_sign)
    $ answer_options, correct_index = game.get_answer_options(current_sign)
    
    "Question [game.current_question] of [game.question_count]"
    "Score: [game.score]/[game.questions_asked]"
    ""
    "Road Sign: [current_sign]"
    "Description: [sign_info['description']]"
    ""
    "What does this sign mean?"
    
    hide common_sign

    menu:
        "[answer_options[0]]":
            $ is_correct = game.check_answer(0, correct_index)
        "[answer_options[1]]":
            $ is_correct = game.check_answer(1, correct_index)
        "[answer_options[2]]":
            $ is_correct = game.check_answer(2, correct_index)
        "[answer_options[3]]":
            $ is_correct = game.check_answer(3, correct_index)
    
    if is_correct:
        show expression Text("✅ Correct! Well done!", size=40) as correct_text at truecenter
        with dissolve
        pause 1.5
        hide correct_text
        with dissolve
    else:
        show expression Text("❌ Incorrect!", size=40) as incorrect_text at truecenter
        with dissolve
        pause 1.0
        hide incorrect_text
        with dissolve
        "The correct answer was: [answer_options[correct_index]]"
        pause 1.5
    
    $ game.next_question()
    jump game_loop

label show_results:
    show common_sign at center with fade
    
    $ result_message, result_icon = game.get_results()
    
    centered """
    [result_icon] Quiz Complete! [result_icon]
    
    Final Score: [game.score]/[game.question_count]
    
    [result_message]
    
    Remember to always drive safely!
    """
    
    pause 2.0
    
    menu:
        "Play Again":
            jump main_menu
        "Exit":
            jump end_game

label end_game:
    show common_sign at center with fade
    
    centered """
    Thanks for playing Road Signs Quiz Game!
    
    🚗 Drive safely! 🚗
    """
    
    return