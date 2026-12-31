"""Fixed facts and rules. Changing a rule here needs the founder's approval."""

RULE_VERSION = "1.0"

# ONS codes, as listed in docs/DATA_DICTIONARY.md section 3.
BOROUGHS = {
    "Birmingham": "E08000025",
    "Coventry": "E08000026",
    "Dudley": "E08000027",
    "Sandwell": "E08000028",
    "Solihull": "E08000029",
    "Walsall": "E08000030",
    "Wolverhampton": "E08000031",
}

CQC_DATA_PAGE = "https://www.cqc.org.uk/about-us/transparency/using-cqc-data"
CQC_HOSTS = {"www.cqc.org.uk", "cqc.org.uk"}
USER_AGENT = "CareIQ data import (github.com/mustafe582/careiq)"

NURSING = "Service type - Care home service with nursing"
RESIDENTIAL = "Service type - Care home service without nursing"

# Only these columns are kept. Everything else, including the registered manager's
# name and all telephone numbers, is dropped as soon as a file is read.
LOCATION_COLUMNS = {
    "Location ID": "cqc_location_id",
    "Location HSCA start date": "registration_start_date",
    "Dormant (Y/N)": "is_dormant",
    "Care home?": "care_home_flag",
    "Location Name": "name",
    "Care homes beds": "bed_count",
    "Location Latest Overall Rating": "overall_rating",
    "Publication Date": "overall_rating_date",
    "Inherited Rating (Y/N)": "is_inherited",
    "Location Local Authority": "local_authority",
    "Location Street Address": "address_line_1",
    "Location Address Line 2": "address_line_2",
    "Location City": "city",
    "Location Postal Code": "postcode",
    "Location Latitude": "latitude",
    "Location Longitude": "longitude",
    "Provider ID": "cqc_provider_id",
    "Provider Name": "provider_name",
    "Provider Ownership Type": "provider_type",
    NURSING: "has_nursing",
    RESIDENTIAL: "has_residential",
    "Location Dual Registered": "dual_registration",
    "Primary ID (Dual registration locations)": "is_dual_primary",
}

RATING_COLUMNS = {
    "Location ID": "cqc_location_id",
    "Service / Population Group": "service_name",
    "Domain": "question",
    "Latest Rating": "rating_value",
    "Publication Date": "report_date",
    "Inherited Rating (Y/N)": "is_inherited",
}

DUAL_COLUMNS = {
    "Location ID": "cqc_location_id",
    "Linked Organisation ID": "linked_location_id",
    "Primary ID": "is_dual_primary",
}

QUESTIONS = {
    "Overall": "overall",
    "Safe": "safe",
    "Effective": "effective",
    "Caring": "caring",
    "Responsive": "responsive",
    "Well-led": "well_led",
}

RATINGS = ("Outstanding", "Good", "Requires improvement", "Inadequate")

# Values CQC publishes in the rating column that are not one of its four ratings.
NOT_A_RATING = {
    "Not Rated",
    "Not applicable",
    "Insufficient evidence to rate",
    "No Approved Rating",
    "Not yet assessed",
    "Evidence requirements partially / not yet scored",
    "Regulations met",
    "Not all regulations met",
}
