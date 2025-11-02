import pandas as pd
import matplotlib.pyplot as plt

# Create the dataset
data = {
    "Name": ["Leamslim", "Aisha Codes", "Jay Hustle", "T-Money", "Karanja Dev", 
             "Bella AI", "Flex Editor", "Zuri Prints", "Crypto Ken", "Coach M"],
    "Hustle Type": ["Automation", "Freelancing", "Ecommerce", "Digital Products", 
                    "Web Dev", "Automation", "Video Editing", "Print-on-demand",
                    "Crypto Trading", "Online Coaching"],
    "Monthly_Income_USD": [750, 600, 1200, 1800, 950, 650, 1400, 500, 2200, 1600]
}

df = pd.DataFrame(data)

# Print the dataset
print(df)