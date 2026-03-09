from core.interfaces.webProviderInterface import WebProvider
from core.constants.variables import ESPN_URL
from core.helpers.formatDate import add_delta_time, base_date_format, format, now, base_date
from core.repository.repository import data_execution_persist

class Espn(WebProvider):

    def __init__(self):
        self.base_url = ESPN_URL
    
    def scrapping(self):
        self.cicle_scrapping()

    def saveData(self,data):
        data_execution_persist(data)

    def scrapping_execution(self,format_base_date,real_date):
        data = []
        soup = self.request_web_scrapping(f"{self.base_url}/{format_base_date}")

        score_boxes = soup.find_all("ul", class_="ScoreboardScoreCell__Competitors")
        print(f"======{real_date}========")
        for t in score_boxes:
            
            match = self.get_item_match(real_date)
  
            div_team = t.findAll("div", class_="ScoreCell__Team")
            quarters_values = t.findAll("div", class_="ScoreboardScoreCell_Linescores")
            score_values = t.findAll("div", class_="ScoreCell__Score")

            if len(div_team) == 0:
                    continue
            
            for index_team,team in enumerate(div_team):

                div_team_name = team.find("div", class_="ScoreCell__TeamName")

                if div_team_name:
                    
                    if  match["team_1"]:
                        match["team_2"] = div_team_name.text
                        print(f"team 2: {match["team_2"]}")
                    else:
                        match["team_1"] = div_team_name.text
                        print(f"team 1: {match["team_1"]}")

                else:
                    print(f"div_team_name not found")

                if len(quarters_values) == 0:
                    print("quarters not found")
                    continue

                quarters_value = quarters_values[index_team]
                quarters = quarters_value.findAll("div", class_="ScoreboardScoreCell__Value")
                
                quarters_line=f"quarters {div_team_name.text}"
                for index_quarter,quarter in enumerate(quarters):

                    if quarter == None: 
                        print("quarter not found")
                        continue

                    value_quarter = quarter.text

                    if value_quarter == "": 
                        value_quarter = 0
                        print("quarter empty")
                        # continue

                    quarters_line+=f" {str(value_quarter)}"
                    match["quarters"]["team_"+str(index_team+1)]["q"+str(index_quarter+1)]=int(value_quarter)
                
                print(quarters_line)
                if len(score_values) == 0:
                    print("score values not found")
                    continue

                score_team = score_values[index_team]
                
                if score_team == None: 
                    print("score team not found")
                    continue
                
                match["score_"+str(index_team+1)]=int(score_team.text)

    
            s1 = int(match.get("score_1", 0))
            s2 = int(match.get("score_2", 0))

            if s1 > s2:
                match["diff"] = s1 - s2
                match["winner"] = match["team_1"]
            elif s2 > s1:
                match["diff"] = s2 - s1
                match["winner"] = match["team_2"]
            elif s2 == 0 and s1 == 0:
                match["diff"] = 0
                match["winner"] = "NOT INITIALIZED"
            else:
                match["diff"] = 0
                match["winner"] = "Empate"

            match["total_points"] = s1+s2
            data.append(match)

        return data


    def cicle_scrapping(self):

        format_today_date = now("%Y%m%d")
        print(f"format_today_date: {format_today_date}")
        
        count=0

        format_base_date = base_date_format()
        native_base_date = base_date()

        while True:
            print(f"evaluatinf for date: {format_base_date}...")

            data_from_page = self.scrapping_execution(format_base_date,format(native_base_date,"%Y-%m-%d"))

            self.saveData(data_from_page)

            if format_base_date == format_today_date:
                break
            else:
                native_base_date = native_base_date + add_delta_time(days=1)
                format_base_date = format(native_base_date)
            
            # count+=1