from nicegui import ui
import os

# Read flashcard data from the cybersecurity.txt file
def load_flashcards():
    flashcards = []
    try:
        with open('cybersecurity.txt', 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if line and not line.startswith('#'):
                    # Split on the first tab character
                    parts = line.split('\t', 1)
                    if len(parts) == 2:
                        question, answer = parts
                        flashcards.append((question.strip(), answer.strip()))
    except FileNotFoundError:
        # If file doesn't exist, create a default set of flashcards
        flashcards = [
            ("What is an organisational goal?", "Broad, long-term outcome that an organisation wants to achieve"),
            ("What is an objective in business?", "Small, achievable tasks that need to be undertaken to accomplish a big task (objectives are measurable)"),
            ("How long do strategic plans typically last?", "Anywhere from two to 25 years"),
            ("What is a mission statement based on?", "The organisation's purpose, visions and values"),
            ("What does a systems analyst do?", "Talks with users and translates their needs into a design which is passed to programmers"),
            ("What is in-house software development?", "Developing software using your own organisation's employees and resources"),
            ("What is external software development?", "Contracting with outside companies or contractors to build software solutions"),
            ("What is outsourcing in software development?", "A strategy where specifications are developed in-house and external agents are contracted to complete the task"),
        ]
    return flashcards

# Create the flashcard application
def create_flashcard_app():
    # Use ui.markdown for title instead of ui.title
    ui.markdown('# Cybersecurity & Python Flashcards')
    ui.markdown('## Learn Cybersecurity and Python Concepts')
    
    flashcards = load_flashcards()
    
    # Create a container for the flashcards
    with ui.column().classes('w-full max-w-2xl mx-auto p-4'):
        # Use a simple variable for current index instead of ui.state
        current_index = [0]
        # Track if answer is visible
        answer_visible = [False]
        
        # Create a card for displaying flashcards
        with ui.card().classes('w-full max-w-2xl mx-auto'):
            # Question display with fixed height
            question_text = ui.html().classes('text-xl font-bold mb-4 min-h-[60px] max-h-[120px] overflow-y-auto')
            
            # Answer display (initially hidden)
            answer_text = ui.html().classes('text-lg mt-4 min-h-[60px] max-h-[180px] overflow-y-auto')
        
        # Navigation buttons outside the card - kept close together
        with ui.row().classes('justify-between w-full mt-4'):
            # Flip button (now outside the card)
            flip_button = ui.button('Answer', on_click=lambda: toggle_answer())
            
            # Space between buttons
            ui.space()
            
            # Next button
            next_button = ui.button('Next', on_click=lambda: navigate(1))
            
            # Progress indicator
            progress_text = ui.label('0/0')
        
        # Function to navigate between flashcards
        def navigate(direction):
            current_index[0] += direction
            
            # Handle wrapping around
            if current_index[0] < 0:
                current_index[0] = len(flashcards) - 1
            elif current_index[0] >= len(flashcards):
                current_index[0] = 0
                
            # Reset answer visibility when navigating
            answer_visible[0] = False
            update_display()
        
        # Function to update the display
        def update_display():
            if flashcards:
                question, answer = flashcards[current_index[0]]
                question_text.set_content(f'<strong>Question:</strong><br>{question}')
                
                # Update answer visibility
                if answer_visible[0]:
                    answer_text.set_content(f'<strong>Answer:</strong><br>{answer}')
                else:
                    answer_text.set_content('')
                    
                progress_text.set_text(f'{current_index[0] + 1}/{len(flashcards)}')
            else:
                question_text.set_content('<p>No flashcards available</p>')
                answer_text.set_content('')
                progress_text.set_text('0/0')
        
        # Function to toggle answer visibility
        def toggle_answer():
            answer_visible[0] = not answer_visible[0]
            update_display()
        
        # Initialize display
        if flashcards:
            update_display()
        else:
            question_text.set_content('<p>No flashcards available</p>')
            answer_text.set_content('')
            progress_text.set_text('0/0')

# Run the application
if __name__ in {"__main__", "__mp_main__"}:
    create_flashcard_app()
    ui.run(host='0.0.0.0', port=8080, title='Cybersecurity Flashcards')
