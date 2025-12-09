

from operator import itemgetter
import requests

def dict_compiler(r, number):
    submission_ids = r.json()
    submission_dicts = []
    for submission_id in submission_ids[:number]:
        url = f" https://hacker-news.firebaseio.com/v0/item/{submission_id}.json?print=pretty"
        r = requests.get(url)
        print(f"id: {submission_id}\tstatus: {r.status_code}")
        response_dict = r.json()
        try:
            response_dict['descendants']
        except KeyError:
            response_dict['descendants'] = -1

        submission_dict = {
        'title': response_dict['title'],
        'hn_link':f"https://news.ycombinator.com/item?id={submission_id}",
        'comments':response_dict['descendants'],
    }
        submission_dicts.append(submission_dict)

    submission_dicts = sorted(submission_dicts, key=itemgetter('comments'), reverse=True)
    return submission_dicts

def _print_results(submission_dicts):
    for submission_dict in submission_dicts:
        print(f"\nTitle: {submission_dict['title']}")
        print(f"Discussion link: {submission_dict['hn_link']}")
        print(f"Comments: {submission_dict['comments']}")
    print("Note: All posts incapable of recieving comments have automatically been given -1 comments to push them to the bottom.")

def main(dict_compiler, _print_results, r, number):
    while number != 0:
        try:
            number = int(input("Please choose the number of results to display. (Max 500)\nIf incorrect input used program will default to 5\nInput 0 to quit"))
            if number > 500:
                raise TypeError
        except TypeError:
            number = 5

        submission_dicts = dict_compiler(r, number)

        _print_results(submission_dicts)
    if number == 0:
        print("Thank you for using this program. Have a nice day!")

url = "https://hacker-news.firebaseio.com/v0/topstories.json?print=pretty"
r = requests.get(url)
print(f"Status code: {r.status_code}")
number = 1

main(dict_compiler, _print_results, r, number)