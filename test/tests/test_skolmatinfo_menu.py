from menu import SkolmatInfoMenu


SAMPLE_WEEK = {
    "year": 2026,
    "weekNumber": 6,
    "freeText": "Med reservation för ändringar i matsedeln",
    "days": {
        "MONDAY": {
            "isOpen": True,
            "rows": [
                {
                    "id": "bccac2df-92b5-4290-8f65-f43960f8aab9",
                    "text": "Spaghetti Baljonese serveras med ketchup",
                    "allergens": ["VEGETARIAN"],
                },
                {
                    "id": "5d18660a-04d9-49dd-84b4-7b5e227ff48e",
                    "text": "Speghetti Bolognese serveras med ketchup",
                    "allergens": ["BEEF", "PORK"],
                },
            ],
        },
        "TUESDAY": {
            "isOpen": True,
            "rows": [
                {
                    "id": "8cf69c1d-51f1-468d-b3eb-1e2ca5f84ebe",
                    "text": "Fiskburgare med bröd, klyftpotatis och örtaioli",
                    "allergens": ["FISH"],
                },
            ],
        },
        "SATURDAY": {
            "isOpen": False,
            "rows": [{"id": "d5ad6243-d92d-4962-b56f-15a852094558", "text": "", "allergens": []}],
        },
        "SUNDAY": {
            "isOpen": False,
            "rows": [{"id": "cff94ca0-df27-441c-9727-76ac40254e4f", "text": "", "allergens": []}],
        },
    },
}


def _menu():
    return SkolmatInfoMenu(
        asyncExecutor=None,
        url="https://www.skolmat.info/matsedlar?countyCode=10&municipalityId=1081&facilityId=63C603F7-53F6-4E8C-B84B-6118D0B595F7",
    )


def test_skolmatinfo_fixurl_extracts_api_endpoint():
    menu = _menu()
    assert menu.url == (
        "https://www.skolmat.info/api/public/matsedlar/"
        "63C603F7-53F6-4E8C-B84B-6118D0B595F7"
    )


def test_skolmatinfo_fixurl_requires_facility_id():
    try:
        SkolmatInfoMenu(asyncExecutor=None, url="https://www.skolmat.info/matsedlar?countyCode=10")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError when facilityId is missing")


def test_skolmatinfo_parse_week_json():
    menu = _menu()

    parsed = menu._parseWeekJson(SAMPLE_WEEK)

    assert sorted(parsed.keys()) == ["2026-02-02", "2026-02-03"]

    day1 = parsed["2026-02-02"]
    assert len(day1) == 2
    assert day1[0]["meal"] == "Lunch"
    assert day1[0]["dish"] == "Spaghetti Baljonese serveras med ketchup"
    assert day1[0]["label"] == "Vegetariskt"
    assert day1[0]["order"] == 1
    assert day1[1]["label"] == "Nötkött, Griskött"
    assert day1[1]["order"] == 2

    day2 = parsed["2026-02-03"]
    assert len(day2) == 1
    assert day2[0]["meal"] == "Lunch"
    assert day2[0]["dish"] == "Fiskburgare med bröd, klyftpotatis och örtaioli"
    assert day2[0]["label"] == "Fisk"
