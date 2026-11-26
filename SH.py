import csv

print("Welcome to the Sports Heroes project")
print('We are going to do some analysis on England Open and BWF World badminton champions')
print('Please see the file analysis.dat for the results')


def print_line(report_line):
  filename = 'analysis.dat'

  with open(filename, mode ='a') as file:
    file.write(report_line)

def print_table(table): 

  filename = 'analysis.dat'

  with open(filename, mode ='a') as file:
    all_keys = list(table[0].keys())

    keys_line = ''
    for key in all_keys:
      keys_line = keys_line + key + (20 - len(key))*' '

    file.write(keys_line + '\n')

    for data in table:
      values_line = ''
      for values in data.values():
        values_line = values_line + str(values) + (20-len(str(values)))*' '

      file.write(values_line + '\n')

def initialize():
  filename = 'analysis.dat'

  with open(filename, mode ='w') as file:
    file.write('Analysis Results \n')


def print_set(winner_set): 
  filename = 'analysis.dat'

  with open(filename, mode ='a') as file:
    for winner in winner_set:
       file.write(winner + ' , ')
    file.write('\n\n')

def readcsvdata(tournament_name):
  filename = tournament_name + '.csv'
  with open(filename, mode ='r', encoding='utf-8-sig') as file:
    csvFile = csv.DictReader(file)
    tournament_data = list(csvFile)

  for data in tournament_data:
    for key in data:
      data[key] = data[key].strip()

  return tournament_data


def analyze(tname, tdata):
  winners_list = []

  for winner in tdata:
    winners_list.append(winner['Champion'])


  winners_set = set(winners_list)
  winners_order = list(winners_set)
  winners_order.sort()

  print_line('Reporting for ' + tname + '\n' )
  print_line('Total Winners : ' + str(len(winners_list)) + '\n')
  print_line('Unique Winners : ' + str(len(winners_set)) + '\n')

  winners_info_list = []  
  for player in winners_order:
    player_info = {}
    selected = [chosen for chosen in tdata if chosen['Champion'] == player]

    player_info['Name'] = player
    player_info['Country'] = selected[0]['Country']
    player_info['Times Won'] = len(selected)
    player_info['Years Won'] = []
    for kk in selected:
      player_info['Years Won'].append(kk['Year'])

    winners_info_list.append(player_info)

  print_table(winners_info_list)

  mto_winners_set = set()

  for player in winners_set:
    mto_winners_set.add(player)

  for player in winners_set:
    selected = [chosen for chosen in winners_info_list if chosen['Name'] == player]
    if selected[0]['Times Won'] == 1:
      mto_winners_set.remove(player)


  return winners_set, mto_winners_set




def comparative_analysis(winner_set1, winner_set2):

  winners_eitheror = winner_set1 | winner_set2
  winners_both = winner_set1 & winner_set2
  winners_only1 = winner_set1 - winner_set2
  winners_only2 = winner_set2 - winner_set1
  winners_onlyone_notboth = winner_set1 ^ winner_set2

  print_line('Winners (Either/Or): ' + str(len(winners_eitheror)) + '\n')
  print_line('These are: \n')
  print_set(winners_eitheror)

  print_line('Winners (Both): ' + str(len(winners_both)) + '\n')
  print_line('These are: \n')
  print_set(winners_both)

  print_line('Winners (Only 1, not both): ' + str(len(winners_onlyone_notboth)) + '\n')

  print_line('These are: \n')
  print_set(winners_onlyone_notboth)

  print_line('Winners (Only England Open, not BWF World): ' + str(len(winners_only1)) + '\n')
  print_line('These are: \n')
  print_set(winners_only1)

  print_line('Winners (Only BWF World, not England Open): ' + str(len(winners_only2)) + '\n')
  print_line('These are: \n')
  print_set(winners_only2)

initialize()

eng_open_data = readcsvdata('EngOpens')
bwf_world_data = readcsvdata('BWFworld')

eng_open_winners, eng_open_mto_winners = analyze('England Open', eng_open_data)
bwf_world_winners, bwf_world_mto_winners = analyze('BWF World', bwf_world_data)

comparative_analysis(eng_open_winners, bwf_world_winners)
