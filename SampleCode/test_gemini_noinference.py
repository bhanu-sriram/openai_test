import os
import pandas as pd
import google.generativeai as genai
from dotenv import load_dotenv
import json
from datetime import datetime

def main():

    start_time = datetime.now()
    def generate_commodity_info(title, link ):
        prompt_title_link = '''"Identify product_line, processor_number, Graphics,ram, storage, screen_size, resolution, Screen_Touch Information from the following string {} and if any data is missing search for missing data in the link {}
                Generate a JSON with exactly 11 columns. The columns should be: [Link],[Title],[product_line_gem_ai], [processor_number_gem_ai], [Graphics_gem_ai], [ram_gem_ai], [storage_gem_ai], [screen_size_gem_ai],[resolution_gem_ai],[Screen_Touch_gem_ai],[Operating_System_gem_ai]
                Do not include any additional columns or extra information. Format the output as a JSON array of objects, 
                where each object has exactly these 9 columns. Do not include explanations or headers outside the JSON."'''

        prompt_link = '''Extract the following attributes strictly and only from the content available in the provided link: {}
                    Attributes to extract:
                    product_line, processor_number, Graphics, ram, storage, screen_size, resolution, Screen_Touch, Backlit_Keyboard, Service_Warranty, Reference_Model_Number, Type (must be one of: 2in1, Clamshell, Tower, All-in-One, Small, Mini, Micro), and Operating_System.
                    
                    Rules:

                    If any attribute is not explicitly stated in the content of the link, return "Not Available" for that field.
                    Do not infer, assume, or hallucinate any information.
                    Do not use external knowledge or context beyond the content of the link.
                    Do not vary the structure or wording between runs for the same input.
                    Output Format: Return a JSON array with exactly one object per product. Each object must contain exactly the following 15 fields:
                    
                    [Link], [Title], [product_line_gem_ai], [processor_number_gem_ai], [Graphics_gem_ai], [ram_gem_ai], [storage_gem_ai], [screen_size_gem_ai], [resolution_gem_ai], [Screen_Touch_gem_ai], [Operating_System_gem_ai], [Backlit_Keyboard], [Service_Warranty], [Reference_Model_Number], [Type]
                    Do not include any additional fields, metadata, or explanations.
                    Output must be a valid JSON array of objects only.
                '''
        try:
            # output = model.generate_content(prompt_title_link.format(title,link))
            output = model.generate_content(prompt_link.format(link))
            output = output.text.replace('json', '').replace('```', '').strip()
            return json.loads(output)[0]
            # return json.loads(output)
        except Exception as e:
            print(f"Error Processing Input - {e}")
            return {}

    load_dotenv(override=True)
    gemini_api_key = os.environ.get('GEMINI_API_KEY', '')
    genai.configure(api_key=gemini_api_key)
    model = genai.GenerativeModel(os.environ.get('GEMINI_MODEL', ''))

    json_output = []
    inp_df = pd.read_excel('BR_OCs_to_add_Jul03Refresh.xlsx','Comp_Dell')
    record_parse=100
    inp_df = inp_df.head(record_parse)

    # inpdata = ['Notebook Acer Aspire 3 A315-56-569f I5 4gb 256gb Ssd Endless', 'Yoga 9i']
    # inplinks = ['https://www.amazon.in/Acer-Processor-LED-Backlit-Win11Home-A324-51/dp/B0D9QLPY8B/ref=sr_1_1_sspa?dib=eyJ2IjoiMSJ9.TLd7AHpXCFyM48gLOk64ihQRtcCYCVWNnj-oxFEnbECJ3XYJ0sKZEsXGPlGViitytb1M2-4DpkUEbc_CtUSrjtqHEQDbVKtYfafH0pLb85KT5zF5ehidOZwk9I5JGcJoCXczM9RUa7gPSUTcztz0_xOJGuetcAuVmjFVHlRdytLHkgoVE6RqwkORfLSwaQvnXBJe07GbfodEuEJ_Dds4vIX7zoGqxn3bFTz6TGb0z28.ZWXt4pagunafaY-Z7P4lWNP8XuuUjSUBFJ-SjWEjWjg&dib_tag=se&keywords=acer%2Ba315-56%2Baspire%2B3%2Blaptop&qid=1752211531&sr=8-1-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1','https://www.lenovo.com/in/en/p/laptops/yoga/yoga-2-in-1-series/yoga-9-14itl5/88ygc901455?orgRef=https%253A%252F%252Fwww.bing.com%252F&msockid=383cd8cc5efa6b280608cec15f6d6a19']
    for ele in zip(inp_df['Prod Description'],inp_df['link']):
        output_dict = generate_commodity_info(ele[0]+' Laptop/desktop specifications',ele[1])
        print(output_dict)
        json_output.append(output_dict)

    # print(json_output)
    df = pd.DataFrame(json_output)
    # print(df)
    df.to_excel('BR_Displays_OCs_Gemini-2.5-Flash_Model_NoInference.xlsx', index=False)
    end_time = datetime.now()

    print(end_time-start_time)
    print(f"Average time elapsed for each link -{(end_time - start_time)/record_parse}")

if __name__ == '__main__':
    main()