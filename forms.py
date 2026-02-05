from bs4 import BeautifulSoup
import requests

def forms_scanner():
    url = input("Enter a URL: ").strip()
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'lxml')

    forms = soup.select('form')
    if forms:
        for f in forms:
            id = f.get('id', 'NO_ID')
            print(f'Form found: {id}')
            action = f.get('action', 'NO_ACTION')
            method = f.get('method', 'GET').upper()
            print(f'- action: {action}')
            print(f'- method: {method}')
            inputs = f.select('input, textarea, select')
            print(f'- inputs count: {len(inputs)}')
            print('- inputs:')
            for i in inputs:
                input_type = i.get('type', 'text')
                name = i.get('name', 'NO_NAME')
                if input_type == "hidden":
                    print("    - [HIDDEN]", name)
                else:
                    print("    -", input_type, name)
            print('')
    else:
        print("No forms found")

if __name__ == '__main__':
    forms_scanner()