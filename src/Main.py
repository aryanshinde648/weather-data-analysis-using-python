import pandas as pd
data = pd.read_csv(r"D:\Study\Diploma\git\weather-data-analysis-using-python\data\weather_data.csv")

class Printer:
    @staticmethod
    def MainMenu():
        print("--------------------------------")
        print("     Weather Data Analysis      ")
        print("--------------------------------")
        print("     Welcome To Main Menu       ")
        print("--------------------------------")
        print("1. Show Data")
        print("2. Menu ")
        print("3. Exit ")
        n=int(input("Enter a option = "))
        return n
    
    @staticmethod
    def Menu():
        print("--------------------------------")
        print("        Welcome To Menu         ")
        print("--------------------------------")
        print("1. Analysing DataFrames ")
        print("2. Find all the unique 'Wind Speed' values in the data. ")
        print("3. Find the number of times when the 'Weather is exactly Clear'.")
        print("4. Find the number of times when the 'Wind Speed was exactly 4 km/h'.")
        print("5. Find out all the Null Values in the data.")
        print("6. Rename the column name 'Weather' of the dataframe to 'Weather Condition'.")
        print("7. What is the mean 'Visibility' ?")
        print("8. What is the Standard Deviation of 'Pressure'  in this data?")
        print("9. What is the Variance of 'Relative Humidity' in this data ?")
        print("10. Find all instances when 'Snow' was recorded. ")
        print("11. Find all instances when 'Wind Speed is above 24' and 'Visibility is 25'.")
        print("12. What is the Mean value of each column against each 'Weather Condition ?")
        print("13. What is the Minimum & Maximum value of each column against each 'Weather Condition ?")
        print("14. Show all the Records where Weather Condition is Fog.")
        print("15. Find all instances when 'Weather is Clear' or 'Visibility is above 40'.")
        print("16. Go To Main Menu")
        z=int(input("Enter your choice = "))
        return z

    @staticmethod
    def Q1():
        print("--------------------------------")
        print("     Welcome To DataFrames      ")
        print("--------------------------------")
        print("1. Info ")
        print("2. head ")
        print("3. shape")
        print("4. index")
        print("5. columns")
        print("6. dtypes")
        print("7. unique")
        print("8. nunique")
        print("9. count")
        print("10. value_counts")
        print("11. Goo To Menu")
        x=int(input("Enter your choice = "))
        match x:
            case 1:
                print("--------------------------------")
                print(data.info())
                print("--------------------------------")
            case 2:
                print("--------------------------------")
                a=int(input("Enter number of rows to show = "))
                print(data.head(a))
                print("--------------------------------")
            case 3:
                print("--------------------------------")
                print(data.shape)
                print("--------------------------------")
            case 4:
                print("--------------------------------")
                print(data.index)
                print("--------------------------------")
            case 5:
                print("--------------------------------")
                print(data.columns)
                print("--------------------------------")
            case 6:
                print("--------------------------------")
                print(data.dtypes)
                print("--------------------------------")
            case 7:
                print("--------------------------------")
                print(data['Weather'].unique())
                print("--------------------------------")
            case 8:
                print("--------------------------------")
                print(data.nunique())
                print("--------------------------------")
            case 9:
                print("--------------------------------")
                print(data.count())
                print("--------------------------------")
            case 10:
                print("--------------------------------")
                print(data['Weather'].value_counts())
                print("--------------------------------")
            case 11:
                return 11
            case _:
                print("\nInvalid option. Try again.\n")
        return x
    
    @staticmethod
    def Q2():
        print("--------------------------------")
        print("data.head() == \n",data.head())
        print("--------------------------------")
        print("data.nunique() == \n",data.nunique())
        print("--------------------------------")
        print("data['Wind Speed_km/h'].nunique()  == \n",data['Wind Speed_km/h'].nunique())
        print("--------------------------------")
        print("data['Wind Speed_km/h'].unique() == \n",data['Wind Speed_km/h'].unique())
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q3():
        print("--------------------------------")
        print(data[data.Weather == 'Clear'])
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q4():
        print("--------------------------------")
        print(data[data['Wind Speed_km/h'] == 4])
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q5():
        print("--------------------------------")
        print("data.isnull().sum() == \n",data.isnull().sum())
        print("--------------------------------")
        print("data.notnull().sum() == \n",data.notnull().sum())
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q6():
        print("--------------------------------")
        data.rename(columns = {'Weather' : 'Weather Condition'}, inplace = True)
        print(data.head())
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q7():
        print("--------------------------------")
        print("Visibility Mean = ",data.Visibility_km.mean())
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q8():
        print("--------------------------------")
        print("Standard Deviation of Pressure = ",data.Press_kPa.std())
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q9():
        print("--------------------------------")
        print("Variance of 'Relative Humidity' = ",data['Rel Hum_%'].var())
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q10():
        print("--------------------------------")
        print(data[data['Weather Condition'] == 'Snow'])
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q11():
        print("--------------------------------")
        print(data[(data['Wind Speed_km/h'] > 24) & (data['Visibility_km'] == 25)])
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q12():
        print("--------------------------------")
        print(data.groupby('Weather Condition').mean(numeric_only=True))
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q13():
        print("--------------------------------")
        print("Minimun = \n",data.groupby('Weather Condition').min())
        print("Maximum = \n",data.groupby('Weather Condition').max())
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q14():
        print("--------------------------------")
        print(data[data['Weather Condition'] == 'Fog'])
        print("--------------------------------")
        return 0
    
    @staticmethod
    def Q15():
        print("--------------------------------")
        print(data[(data['Weather Condition'] == 'Clear') | (data['Visibility_km'] > 40)].tail(50))
        print("--------------------------------")
        return 0
            



class Project:
    p = Printer()
    n=30
    z = 30
    while n != 0:
        n = p.MainMenu()
        match n:
            case 1:
                print(data)
            case 2:
                while z != 16:
                    z = p.Menu()
                    match z:
                        case 1:
                            while True:
                                x = p.Q1()
                                if x == 11:
                                    break  # Go back to Menu
                        case 2:
                            p.Q2()  
                        case 3:
                            p.Q3()
                        case 4:
                            p.Q4()
                        case 5:
                            p.Q5()
                        case 6:
                            p.Q6()
                        case 7:
                            p.Q7()
                        case 8:
                            p.Q8()
                        case 9:
                            p.Q9()
                        case 10:
                            p.Q10()
                        case 11:
                            p.Q11()
                        case 12:
                            p.Q12()
                        case 13:
                            p.Q13()
                        case 14:
                            p.Q14()
                        case 15:
                            p.Q15()
                        case 16:
                            break  # Exit inner menu, return to main menu
                        case _:
                            print("\nInvalid option. Try again.\n")
            case 3:
                n=0
                print("--------------------------------")
                print("           Exited               ")
                print("--------------------------------")

            case _:
                print("\nInvalid option. Try again.\n")


main = Project()