"""
gui/pages/__init__.py — Export semua halaman utama OutfitEngine (Flet).
"""

from gui.pages.dashboard_page import DashboardPage
from gui.pages.criteria_page import CriteriaPage
from gui.pages.wardrobe_page import WardrobePage
from gui.pages.studio_page import StudioPage
from gui.pages.saved_outfits_page import SavedOutfitsPage
from gui.pages.analytics_page import AnalyticsPage
from gui.pages.login_page import LoginPage

__all__ = [
    "DashboardPage",
    "CriteriaPage",
    "WardrobePage",
    "StudioPage",
    "SavedOutfitsPage",
    "AnalyticsPage",
    "LoginPage"
]
