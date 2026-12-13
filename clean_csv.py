import pandas as pd
import numpy as np


VARS = [
    # Identifiers
    "STU_ID",   # Student ID

    # Target
    "X3TGPATOT",  # Overall GPA computed (continuous, but I think it is rounded to .5)

    # Sensitive attributes
    "X1SEX",  # Student's sex
              # 1 = Male, 2 = Female, -9 = Missing
    "X1RACE",  # Student's race/ethnicity composite
               # 1 = Amer. Indian/Alaska Native, non-Hispanic
               # 2 = Asian, non-Hispanic
               # 3 = Black/African-American, non-Hispanic
               # 4 = Hispanic, no race specified
               # 5 = Hispanic, race specified
               # 6 = More than one race, non-Hispanic
               # 7 = Native Hawaiian/Pacific Islander, non-Hispanic
               # 8 = White, non-Hispanic
               # -9 = Missing
    "X1HISPANIC",  # Student is Hispanic/Latino/Latina composite
                   # 0 = No, 1 = Yes, -9 = Missing
    "X1NATIVELANG",  # Student's native language -5 so it is suppresed
                     
    "X1STDOB",  # Student's date of birth (YYYYMM), numeric

    # Family background (possible proxies for the sensitive attributes)
    "X1SES",  # Socio-economic status composite (continuous)
    "X1FAMINCOME",  # Total family income from all sources 2008
                    # 1 = <= $15,000
                    # 2 = > $15,000 and <= $35,000
                    # 3 = > $35,000 and <= $55,000
                    # 4 = > $55,000 and <= $75,000
                    # 5 = > $75,000 and <= $95,000
                    # 6 = > $95,000 and <= $115,000
                    # 7 = > $115,000 and <= $135,000
                    # 8 = > $135,000 and <= $155,000
                    # 9 = > $155,000 and <= $175,000
                    # 10 = > $175,000 and <= $195,000
                    # 11 = > $195,000 and <= $215,000
                    # 12 = > $215,000 and <= $235,000
                    # 13 = > $235,000
                    # -8 = Unit non-response, 
                    # -9 = Missing
    "X1POVERTY",  # Poverty indicator (relative to 100% of Census poverty threshold)
                  # 0 = At or above poverty threshold, 1 = Below poverty threshold
                  # -8 = Unit non-response, -9 = Missing
    "X1HHNUMBER",  # Number of 2009 household members
                   # 2 to 10 = that many members, 11 = 11+ members
                   # -8 = Unit non-response, -9 = Missing
    "X1PAREDU",  # Parents'/guardians' highest level of education
                 # 1 = Less than high school
                 # 2 = High school diploma or GED
                 # 3 = Associate's degree
                 # 4 = Bachelor's degree
                 # 5 = Master's degree
                 # 7 = Ph.D/M.D/Law/other high level professional degree
                 # -8 = Unit non-response, -9 = Missing
    "X1MOMEDU",  # Mother's/female guardian's highest level of education
                 # 0 = No bio/adoptive/step-mother in household
                 # 1 to 7 = same codes as X1PAREDU
                 # -8 = Unit non-response, -9 = Missing
    "X1DADEDU",  # Father's/male guardian's highest level of education
                 # 0 = No bio/adoptive/step-father in household
                 # 1 to 7 = same codes as X1PAREDU
                 # -8 = Unit non-response, -9 = Missing
    "X1PAR1EMP",  # Parent 1: employment status
                  # 1 = Never worked for pay
                  # 2 = Not currently working for pay
                  # 3 = Currently working part time (< 35 hrs/wk)
                  # 4 = Currently working full time (>= 35 hrs/wk)
                  # -8 = Unit non-response, -9 = Missing
    "X1PAR2EMP",  # Parent 2: employment status
                  # 1 to 4 = same codes as X1PAR1EMP
                  # -7 = Item legitimate skip/NA, -8 = Unit non-response, -9 = Missing
    "X1PAREDEXPCT",  # How far in school parent thinks 9th grader will go
                     # 1 = Less than high school
                     # 2 = High school diploma or GED
                     # 3 = Start an Associate's degree
                     # 4 = Complete an Associate's degree
                     # 5 = Start a Bachelor's degree
                     # 6 = Complete a Bachelor's degree
                     # 7 = Start a Master's degree
                     # 8 = Complete a Master's degree
                     # 9 = Start Ph.D/M.D/Law/other professional degree
                     # 10 = Complete Ph.D/M.D/Law/other professional degree
                     # 11 = Don't know
                     # -8 = Unit non-response, -9 = Missing

    # Student attitudes and school feeling (all continuous scales, no value labels)
    "X1MTHID",  # Scale of student's mathematics identity
    "X1MTHUTI",  # Scale of student's mathematics utility
    "X1MTHEFF",  # Scale of student's mathematics self-efficacy
    "X1MTHINT",  # Scale of student's interest in fall 2009 math course
    "X1SCIID",  # Scale of student's science identity
    "X1SCIUTI",  # Scale of student's science utility
    "X1SCIEFF",  # Scale of student's science self-efficacy
    "X1SCIINT",  # Scale of student's interest in fall 2009 science course
    "X1SCHOOLBEL",  # Scale of student's sense of school belonging
    "X1SCHOOLENG",  # Scale of student's school engagement
    "X1STUEDEXPCT",  # How far in school 9th grader thinks he/she will get
                     # 1 to 11 = same codes as X1PAREDEXPCT
                     # -8 = Unit non-response

    # Prior ability and special needs
    "X1TXMTSCOR",  # Mathematics standardized theta score (continuous)
    "X1IEPFLAG",  # Individualized Education Plan
                  # 0 = Student has no IEP, 1 = Student has an IEP, -9 = Missing

    # School context
    "X1CONTROL",  # School control
                  # 1 = Public, 2 = Catholic or other private
    "X1LOCALE",  # School locale (urbanicity)
                 # 1 = City, 2 = Suburb, 3 = Town, 4 = Rural
    "X1REGION",  # School geographic region
                 # 1 = Northeast, 2 = Midwest, 3 = South, 4 = West
    "X1SCHOOLCLI",  # Scale of administrator's assessment of school climate (continuous)
]

names = list(VARS)  # only the keys are used now, the positions are ignored

df = pd.read_csv("hsls09_16_student_pets_pear_v1_0.csv", usecols=names)
df.to_csv("dataset.csv", index=False)
print(df.shape)