# Highperformr Assessment
# AI Company Data Enrichment Pipeline

import os
import json
import time
import pandas as pd
from tqdm import tqdm
from dotenv import load_dotenv
from groq import Groq


# Load API Key

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# Load Input Dataset

df = pd.read_csv("input.csv")


# Create output columns

df["company_name"] = df["input-company-name"]
df["company_domain"] = df["input-company-domain"]

df["ceo"] = ""
df["founder"] = ""
df["confidence"] = ""


# Company Name Enrichment

def enrich_company(domain):

    prompt = f"""
You are a company research assistant.

Find information about this domain:

Domain:
{domain}

Return ONLY JSON:

{{
"company_name":"",
"confidence":"High/Medium/Low"
}}

Rules:
- Do not guess.
- If unavailable return Not Found.
"""

    try:

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ]
        )


        text = response.choices[0].message.content

        text = text.replace("```json","").replace("```","")

        return json.loads(text)


    except Exception as e:

        return {
            "company_name":"Not Found",
            "confidence":"Low"
        }



# CEO Founder Enrichment

def enrich_leadership(company, domain):

    prompt = f"""

Find leadership information.

Company:
{company}

Domain:
{domain}


Return ONLY JSON:

{{
"ceo":"",
"founder":"",
"confidence":""
}}


Rules:
- Do not guess.
- If unavailable write Not Found.
"""


    try:

        response = client.chat.completions.create(

            model="llama-3.1-8b-instant",

            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ]
        )


        text=response.choices[0].message.content

        text=text.replace("```json","").replace("```","")

        return json.loads(text)


    except Exception:

        return {

            "ceo":"Not Found",
            "founder":"Not Found",
            "confidence":"Low"

        }



# Fill Missing Company Names

missing_rows = df[df["company_name"].isna()]


for idx,row in tqdm(
    missing_rows.iterrows(),
    total=len(missing_rows)
):

    result = enrich_company(
        row["company_domain"]
    )


    df.loc[idx,"company_name"] = result["company_name"]

    df.loc[idx,"confidence"] = result["confidence"]


    time.sleep(2)



# Find CEO and Founder


for idx,row in tqdm(
    df.iterrows(),
    total=len(df)
):


    result = enrich_leadership(
        row["company_name"],
        row["company_domain"]
    )


    df.loc[idx,"ceo"] = result["ceo"]

    df.loc[idx,"founder"] = result["founder"]


    if df.loc[idx,"confidence"] == "":
        df.loc[idx,"confidence"] = result["confidence"]


    time.sleep(2)



# Save Output


df.to_csv(
    "output.csv",
    index=False
)


print("✅ Enrichment completed successfully!")
print("Output saved as output.csv")