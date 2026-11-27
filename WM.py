import time
import random

def short_form(index, *words, **options):
  short_code = ''

  try:
    for word in words:
      short_code = short_code + word[index]


    for option_name in options:
      if option_name == 'prefix':
        short_code = options[option_name] + short_code
      elif option_name == 'suffix':
        short_code = short_code + options[option_name]
      else:
        print('That option is not recognized. Check how it is spelled.')

  except TypeError as e:
    print('One of the values has the wrong type:', e)
  except IndexError as e:
    print('That position is outside one of the words:', e)
  except Exception as e:
    print('An unexpected problem occurred:', e)
  else:
    return short_code
  finally:
    print("The short-code step is complete.")


name_weights = {'name':10, 'surname':20, 'nickname': 30, 'alias': 40, 'aka':50}

def name_strength(**name_fields):
  strength_score = 0
  try:
    for field_name, field_value in name_fields.items():
      strength_score += name_weights[field_name]*len(field_value)
  except KeyError as e:
    print('One of the name fields is not supported:', e)
  else: 
    return strength_score


def validate(**player_data):
  try:
    assert player_data['sc'] != None
    assert player_data['ns'] != None
  except KeyError as e:
    print('A required value is missing.')
    print('Validation stopped because of:', e)
  except AssertionError:
    print('A value from an earlier step is empty.')
    print('The details could not be validated.')
  else:
    print('The first checks passed.')
    print('Running the final checks now.')
    print('Connecting to the validation service...')
    try:
      deep_validate(player_data)
    except ValueError:
      print('The final checks found a problem.')
      print('Validation was not successful.')
    else:
      print('All checks passed. Validation was successful!')
      print('Welcome aboard!')
    finally:
      print('The validation connection is now closed.')

def deep_validate(player_data):
  print(player_data)

  strength_limit = random.randint(1, 200)
  short_code_limit = random.randint(10, 20)

  print()
  print(strength_limit, short_code_limit)
  print()

  if player_data['ns'] > strength_limit or len(player_data['sc']) > short_code_limit:
    raise ValueError


print('Welcome to the Programmer Hub!')
print("You have been learning Python, so it is time to put it into practice.")
print('Use the command line to build your own welcome kit.')

print()

print('There are three steps: make a short code, calculate your name strength, and validate both.')

print('To make a short code, try: sc = short_form(0, "your", "words", prefix="...", suffix="...")')
print('To calculate name strength, try: ns = name_strength(name="...", surname="...", nickname="...", alias="...", aka="...")')
print('To check both results, use: validate(sc=sc, ns=ns)')

print('You are ready to begin!')

print(' ')
