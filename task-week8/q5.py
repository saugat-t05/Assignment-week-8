# Given a list of course dictionaries, write a Python program using a lambda function
# to filter and display only those courses that belong to the 'history' genre.
# course = [ {'title': 'Ancient Civilizations', 'genre': 'history'}, {'title': 'Corporate
# Finance', 'genre': 'commerce'}, {'title': 'Modern World History', 'genre': 'history'} ] 

course = [ {'title': 'Ancient Civilizations', 'genre': 'history'}, 
          {'title': 'CorporateFinance', 'genre': 'commerce'}, 
          {'title': 'Modern World History', 'genre': 'history'} ]  

history_courses=list(filter(lambda h: h['genre']=='history',course ))
print(history_courses) 