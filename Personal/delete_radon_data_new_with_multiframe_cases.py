# -*- coding: utf-8 -*-
"""
Created on Wed Mar 18 11:48:51 2026

@author: Subin-PC
"""

# -*- coding: utf-8 -*-
"""
Created on Sun Mar  8 11:49:16 2026
@author: Subin-PC
"""
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

ORTHANC_URL = "http://localhost:8041"
CREDENTIALS = ("admin", "password")
MAX_WORKERS = 10  # Adjust based on your Orthanc server capacity

# PATIENT_IDS = [
#     "3017615", "3923", "12139", "1676", "DR KURIAN BABU - 250218071",
#     "1003938", "11329", "002470712", "10511", "5758", "12564", "11327",
#     "107669", "1003899", "8956", "32892", "32536", "002470712"
# ]
PATIENT_IDS = []

# STUDY_INSTANCE_UIDS = [
#     "1.2.840.113619.2.55.3.2831200001.574.1641436730.446",
#     "1.2.250.1.90.4.3706890026.20250228095324.3776.1"
#     # Add more Study Instance UIDs here
# ]
STUDY_INSTANCE_UIDS = []

# Orthanc UUIDs extracted directly from explorer URLs
ORTHANC_STUDY_UUIDS = [
    "43592112-d13a3f98-5e7c2fd6-61f33719-d185b9be",
    "df7c1575-c3764fdb-e023e812-fabaa64f-ecaa88e5",
    "bc49239e-166e7db8-85c59cf7-a898d113-a8a182cb",
    "f2a8f1b3-ae380db9-f3da76cd-fa285850-e3c55810",
    "25d38b62-2b63185a-08140a0c-0dabeeb6-eb128598",
    "88e09457-a84c3986-6ec75265-483435eb-2ab3b39b",
    "64150328-152d7706-28b41d94-a3255a3b-a2699ba4",
    "07ac8905-0198f3fa-b339728b-bff4bf0d-39c0c32c",
    "67251459-13759bdd-c3a03281-e8e71448-8ce80943",
    "8d00acf9-3ead614a-1cd8a5a2-bd2b9775-45277169",
    "d6eff764-95427fc3-040e5c67-8fcf3bd4-058b930e",
    "38e4b36a-ab17ca6c-050472e3-893505aa-09ce285f",
    "87d91272-5d3818d5-3245e9f1-cb76136e-b8630852",
    "d5cc90ec-1f8722b9-d6de819a-6693c030-09a8248f",
    "cd6d21b1-3dd6f33f-7c9fbbc8-02e47dcc-0ea92236",
    "a1a7c882-767ea7ab-b2e93390-682a2f19-6233526a",
    "a8407551-46039994-300d74ad-a15f0743-2a9a37c1",
    "dac23cb8-04f7bdec-494869c6-fda62e82-f1c4f43a",
    "bf38e610-9d65ca2b-89b034e3-c91e43f3-52ae62eb",
    "352fcea8-fe31ad8a-efa41c5a-76472c16-3ec90910",  # added
    "6205c408-65ec1ad2-7e4805cd-8c21e848-80c3fc16",  # added
    "db722f4c-f0101d4f-21aff815-59871a80-cda872db",  # added
    "e129b19e-527f724c-2ec39c1a-dbd2b787-4868b311",  # added
    "444da1a1-fa862032-5b43a435-dd828359-f9e794d3",
]
session = requests.Session()
session.auth = CREDENTIALS


def find_and_delete_patient(patient_id):
    try:
        response = session.post(
            f"{ORTHANC_URL}/tools/find",
            json={"Level": "Patient", "Query": {"PatientID": patient_id}}
        )
        response.raise_for_status()
        uuids = response.json()
        if not uuids:
            return patient_id, "NOT FOUND", []
        deleted = []
        for uuid in uuids:
            del_response = session.delete(f"{ORTHANC_URL}/patients/{uuid}")
            del_response.raise_for_status()
            deleted.append(uuid)
        return patient_id, "OK", deleted
    except requests.RequestException as e:
        return patient_id, f"ERROR: {e}", []


def find_and_delete_study(study_instance_uid):
    try:
        response = session.post(
            f"{ORTHANC_URL}/tools/find",
            json={"Level": "Study", "Query": {"StudyInstanceUID": study_instance_uid}}
        )
        response.raise_for_status()
        uuids = response.json()
        if not uuids:
            return study_instance_uid, "NOT FOUND", []
        deleted = []
        for uuid in uuids:
            del_response = session.delete(f"{ORTHANC_URL}/studies/{uuid}")
            del_response.raise_for_status()
            deleted.append(uuid)
        return study_instance_uid, "OK", deleted
    except requests.RequestException as e:
        return study_instance_uid, f"ERROR: {e}", []


def delete_study_by_uuid(orthanc_uuid):
    """Delete a study directly using its Orthanc UUID (no lookup needed)."""
    try:
        del_response = session.delete(f"{ORTHANC_URL}/studies/{orthanc_uuid}")
        if del_response.status_code == 404:
            return orthanc_uuid, "NOT FOUND"
        del_response.raise_for_status()
        return orthanc_uuid, "OK"
    except requests.RequestException as e:
        return orthanc_uuid, f"ERROR: {e}"


def main():
    # Step 1: Delete by Patient IDs
    print("=" * 50)
    print("STEP 1: Deleting by Patient IDs")
    print("=" * 50)
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(find_and_delete_patient, pid): pid for pid in PATIENT_IDS}
        for future in as_completed(futures):
            patient_id, status, deleted = future.result()
            if status == "OK":
                print(f"[OK]  Patient {patient_id} → deleted {len(deleted)} record(s): {deleted}")
            elif status == "NOT FOUND":
                print(f"[--]  Patient {patient_id} → not found")
            else:
                print(f"[ERR] Patient {patient_id} → {status}")

    # Step 2: Delete by Study Instance UIDs
    print("\n" + "=" * 50)
    print("STEP 2: Deleting by Study Instance UIDs")
    print("=" * 50)
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(find_and_delete_study, uid): uid for uid in STUDY_INSTANCE_UIDS}
        for future in as_completed(futures):
            study_uid, status, deleted = future.result()
            if status == "OK":
                print(f"[OK]  Study {study_uid} → deleted {len(deleted)} record(s): {deleted}")
            elif status == "NOT FOUND":
                print(f"[--]  Study {study_uid} → not found")
            else:
                print(f"[ERR] Study {study_uid} → {status}")

    # Step 3: Delete by Orthanc UUIDs (from explorer URLs)
    print("\n" + "=" * 50)
    print("STEP 3: Deleting by Orthanc Study UUIDs")
    print("=" * 50)
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(delete_study_by_uuid, uuid): uuid for uuid in ORTHANC_STUDY_UUIDS}
        for future in as_completed(futures):
            uuid, status = future.result()
            if status == "OK":
                print(f"[OK]  UUID {uuid} → deleted")
            elif status == "NOT FOUND":
                print(f"[--]  UUID {uuid} → not found")
            else:
                print(f"[ERR] UUID {uuid} → {status}")


if __name__ == "__main__":
    main()