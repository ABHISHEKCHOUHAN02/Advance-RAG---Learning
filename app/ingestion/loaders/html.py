from bs4 import BeautifulSoup
import logfire  # logfire is a logging library that sends logs to Logflare, it is used for logging in this code.

def parse_html(file_path: str):
    
    """ 
    Parse HTML content using BeautifulSoup
    Clean Scripts, styles, and extract text content from the HTML file for RAG.
    """
    with logfire.span(" HTML Parsing", filename=file_path):
        
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                html_content = file.read()
            
            # Create a BeautifulSoup object and specify the parser
            soup = BeautifulSoup(html_content, 'html.parser')
            
            # Remove script and style elements
            for script_or_style in soup(['script', 'style', 'noscript', 'meta']):
                script_or_style.decompose()  # Remove these tags from the soup
            
            # Get text content and clean it up
            text_content = soup.get_text(separator='\n', strip=True)
            
            #clean up multiple newlines and whitespace
            lines = (line.strip() for line in text_content.splitlines())
            chunks= (pharse.strip() for line in lines for pharse in line.split("  "))
            text_content = '\n'.join(chunk for chunk in chunks if chunk)

            return text_content
        except Exception as e:
            logfire.error("❌Error occurred while parsing HTML file", filename=file_path, error=str(e))
            raise