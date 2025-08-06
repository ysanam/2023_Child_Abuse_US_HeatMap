from logging import exception
import os 
import pdfplumber 
import pandas as pd 
import configparser

def data_extractor():

    config = configparser.ConfigParser()
    config.read('config.ini')

    #pdf_path = "C:/Users/dpava/source/SPCC/cm2023.pdf"
    #output_dir = "C:/Users/dpava/source/SPCC"
    #output_file = os.path.join(output_dir, "dataframes.csv")

    #start_page = 60 
    #end_page = 70

    pdf_path = config['paths']['pdf_path']
    output_dir = config['paths']['output_dir']
    #output_file = os.path.join(output_dir, "dataframes.csv")

    start_page = int(config['pages']['start_page'])
    end_page = int(config['pages']['end_page'])

    required_keywords = [kw.strip().lower() for kw in config['keywords']['required_keywords'].split(',')]

    os.makedirs(output_dir, exist_ok=True)

    table_count = 0

    with pdfplumber.open(pdf_path) as pdf:
        for page_number in range(start_page - 1, end_page):
            page = pdf.pages[page_number]  
            tables = page.extract_tables()

            try: 
                for i, table in enumerate(tables):
                    if not table or len(table) < 2:
                        continue



                headers = [col.strip().lower() for col in table[0] if col]

                if any(keyword.lower() in header for header in headers for keyword in required_keywords):
                    df = pd.DataFrame(table[1:], columns = table[0]) 
                    #df['SourcePage'] = page_number + 1
                    
                    output_file = os.path.join(output_dir, f"victims_table_page{page_number + 1}_table{i + 1}.csv")
                    df.to_csv(output_file, index = False)
                    table_count += 1

            except exception as e:
                print (f"Error: {e}")

    if table_count == 0:
        print("No matching tables")
    else:
        print("tables found")


if __name__ == "__main__":
    data_extractor()



