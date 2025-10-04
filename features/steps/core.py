# mypy: ignore-errors
# pylint: disable=not-callable
from behave.runner import Context
from behave import given
from features.pages.dialog import WhatsNew, Welcome


@given(u'I launched the app in a clean state')
def step_impl(context: Context):
    whats_new_dialog = WhatsNew(context.driver)
    whats_new_dialog.close()
    welcome_dialog = Welcome(context.driver)
    welcome_dialog.close()