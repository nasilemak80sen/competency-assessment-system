"""UI contract checks for the directory-first personnel administration page."""
import ast
from pathlib import Path


PAGE_PATH = Path(__file__).resolve().parents[1] / "v2" / "pages" / "07_Admin.py"
SOURCE = PAGE_PATH.read_text(encoding="utf-8")


def test_personnel_admin_page_is_valid_python():
    ast.parse(SOURCE)


def test_directory_and_profile_editor_share_one_workspace():
    assert 'directory_tab, assessment_tab, archive_tab = st.tabs(' in SOURCE
    assert 'with directory_tab:' in SOURCE
    assert 'with profile_col:' in SOURCE
    assert 'with add_tab:' not in SOURCE
    assert 'with edit_tab:' not in SOURCE
    assert 'edit_id = st.session_state.get("admin_selected_person_id")' in SOURCE
    assert 'admin_edit_person_picker' not in SOURCE
    assert 'st.session_state.get("admin_selected_person_id")' in SOURCE
    assert 'Select an employee from the directory to view and edit their profile.' in SOURCE
    assert 'admin_show_add_personnel_form' in SOURCE
    assert 'if active_people.empty: st.stop()' not in SOURCE


def test_directory_supports_search_filters_and_single_row_selection():
    assert 'Search personnel' in SOURCE
    assert 'Department' in SOURCE
    assert 'Employment' in SOURCE
    assert 'Salary grade' in SOURCE
    assert 'on_select="rerun"' in SOURCE
    assert 'selection_mode="single-row"' in SOURCE
    assert 'all_people["is_active"] = all_people["is_active"].fillna(True).astype(bool)' in SOURCE


def test_blank_personnel_dates_stay_blank_in_create_and_edit_forms():
    assert 'def _optional_date(value)' in SOURCE
    assert 'return None if pd.isna(parsed) else parsed.date()' in SOURCE
    assert 'value=_optional_date(source.get("Joining Date"))' in SOURCE
    assert 'value=_optional_date(source.get("Contract Expire Date"))' in SOURCE
    assert 'value=_optional_date(source.get("Chat Date"))' in SOURCE
    assert "def _first_optional_date(*values)" in SOURCE
    assert "def _first_optional_date(*values)" in SOURCE
    assert 'value=date.today()' in SOURCE  # Only the new assessment date is defaulted.


def test_archive_and_restore_use_existing_personnel_service_methods():
    assert 'ok, message = delete_personnel(' in SOURCE
    assert 'changed_by=_current_admin_actor()' in SOURCE
    assert 'ok, message = update_personnel(' in SOURCE
    assert 'restore_id, {"is_deleted": False, "is_active": True}' in SOURCE
    assert '"is_deleted": False, "is_active": True' in SOURCE
    assert 'Type the Staff ID to confirm' in SOURCE
    assert 'I confirm this personnel record should be restored.' in SOURCE


def test_existing_service_boundaries_are_used_for_personnel_crud():
    assert 'from services.personnel_service import' in SOURCE
    assert 'add as add_personnel' in SOURCE
    assert 'all as get_all_personnel' in SOURCE
    assert 'delete as delete_personnel' in SOURCE
    assert 'update as update_personnel' in SOURCE


def test_tenure_inputs_preserve_legacy_values_above_sixty_without_crashing():
    assert "def _numeric_widget_max(value, expected_max=60.0)" in SOURCE
    assert "return min(600.0, max(float(expected_max), current * 1.25))" in SOURCE
    assert 'max_value=_numeric_widget_max(source.get("Years in PET"))' in SOURCE
    assert 'max_value=_numeric_widget_max(source.get("Years of RE Experience"))' in SOURCE
    assert 'max_value=_numeric_widget_max(source.get("Years in Salary Grade"))' in SOURCE
    assert "Existing values are preserved for review; " in SOURCE
