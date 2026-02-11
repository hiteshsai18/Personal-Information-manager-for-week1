Overview
A simple Python console application that collects and displays personal information. Pre-stores basic details and prompts users for additional preferences through an interactive questionnaire.

Intern Details:

Intern Name: Hitesh Sai Emmaneni

Intern ID: EMP20260210-6160

  Features
   Welcome message with ASCII art borders

   Pre-loaded personal information (name, age, city, hobby)

   Interactive questionnaire for:

     1)Blanket & Netflix food preference

     2)Dream location

     3)Primary interest (politics/sports/entertainment)

   Input validation (prevents empty responses)

   Age conversion to months

   Formatted information display

   Goodbye message

  Demo Output
**************************************************
    PERSONAL INFORMATION MANAGER    
**************************************************
--------------------------------------------------
  Welcome! 
--------------------------------------------------

A little additinal quessionaire about yourself:
--------------------------------------------------
What's your blanket and netflix food? [User Input]
What's your dream location? [User Input]
where does your interest lies ? [User Input]

**************************************************
       YOUR INFORMATION        
**************************************************

Name: Michael P. Jackson
Age: 25 years (300 months old)
City: New York
Hobby: Photography

Favorite Food: [User Input]
Dream Location: [User Input]
Favorite Color: [User Input]

--------------------------------------------------
Thanks for using this program!
--------------------------------------------------
Pre-stored Data
python
name = "Michael P. Jackson"
age = 25
city = "New York" 
hobby = "Photography"
  Usage
1)Save code as personal_info_manager.py

2)Run: python personal_info_manager.py

3)Answer the questionnaire prompts

4)View your complete profile summary

  Requirements
1)Python 3.x (f-strings used, so Python 3.6+)

Improvements Made
1)Fixed syntax error: Removed trailing comma in print("*" * 50,)

2)Consistent input validation loops

3)Clean formatting with borders and spacing

  Tech Stack
Language: Python 3.6+

Concepts Used: Variables, Input/Output, f-strings, loops, string formatting

Project Status: Complete and functional