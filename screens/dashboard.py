# screens/dashboard.py - FIXED VERSION (Events show after profile update)

from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField
from kivy.uix.button import Button
from kivymd.uix.toolbar import MDTopAppBar
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton, MDRaisedButton, MDIconButton
from kivy.app import App
from widgets.event_card import EventCard
from kivy.metrics import dp
from kivy.clock import Clock
import pandas as pd
import os


class Dashboard(MDScreen):
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.dialog = None
        self.events = []
        self.events_container = None
        self.edit_profile_dialog = None
        self._is_built = False
        self._events_loaded = False
    
    def on_enter(self):
        """Only rebuild if necessary - PREVENTS LAG"""
        app = App.get_running_app()
        user = app.current_user
        
        if not user:
            app.sm.current = 'login'
            return
        
        # If UI needs rebuild, clear everything
        if not self._is_built:
            self.build_ui(user)
            self._is_built = True
            self._events_loaded = False  # FIXED: Reset events flag when rebuilding
        
        # Load events if not loaded
        if not self._events_loaded:
            Clock.schedule_once(lambda dt: self.load_events(), 0.1)
            self._events_loaded = True
    
    def on_leave(self):
        """Called when leaving screen"""
        pass
    
    def build_ui(self, user):
        """Build UI only once"""
        self.clear_widgets()
        self.md_bg_color = [0.94, 0.95, 0.97, 1]
        
        main_layout = MDBoxLayout(orientation="vertical")
        
        toolbar = MDTopAppBar(
            title=f"Welcome, {user.name.split()[0]}!",
            right_action_items=[
                ["account-circle", lambda x: self.show_profile()],
                ["bell-outline", lambda x: self.show_notifications()],
                ["logout", lambda x: self.logout()]
            ],
            md_bg_color=[0.09, 0.37, 0.73, 1],
            elevation=0
        )
        
        scroll = MDScrollView()
        content = MDBoxLayout(
            orientation="vertical",
            spacing=dp(20),
            size_hint_y=None,
            padding=dp(20)
        )
        
        content.bind(minimum_height=content.setter('height'))
        
        content.add_widget(self.create_welcome_card(user))
        content.add_widget(self.create_quick_actions_card())
        content.add_widget(self.create_events_section())
        
        scroll.add_widget(content)
        
        main_layout.add_widget(toolbar)
        main_layout.add_widget(scroll)
        
        self.add_widget(main_layout)
    
    # ------------------- UI COMPONENTS -------------------
    
    def create_welcome_card(self, user):
        """Enhanced welcome banner"""
        return MDCard(
            MDBoxLayout(
                MDBoxLayout(
                    MDLabel(
                        text=f"Hello, {user.name}!",
                        font_style="H5",
                        theme_text_color="Custom",
                        text_color=[1, 1, 1, 1],
                        bold=True,
                        size_hint_y=None,
                        height=dp(35)
                    ),
                    MDLabel(
                        text=f"{user.department} • {user.year}",
                        theme_text_color="Custom",
                        text_color=[1, 1, 1, 0.9],
                        font_style="Body2",
                        size_hint_y=None,
                        height=dp(22)
                    ),
                    MDLabel(
                        text=f"Interests: {', '.join(user.interests[:3])}",
                        theme_text_color="Custom",
                        text_color=[1, 1, 1, 0.85],
                        font_style="Caption",
                        size_hint_y=None,
                        height=dp(20)
                    ),
                    orientation="vertical",
                    spacing=dp(6),
                    size_hint_x=0.68
                ),
                MDBoxLayout(
                    MDIconButton(
                        icon="account-circle",
                        icon_size="60sp",
                        theme_icon_color="Custom",
                        icon_color=[1, 1, 1, 0.9],
                        pos_hint={'center_x': 0.5}
                    ),
                    MDLabel(
                        text="Active\nStudent",
                        font_style="Caption",
                        halign="center",
                        theme_text_color="Custom",
                        text_color=[1, 1, 1, 1],
                        size_hint_y=None,
                        height=dp(28)
                    ),
                    orientation="vertical",
                    spacing=dp(0),
                    size_hint_x=0.32
                ),
                orientation="horizontal",
                padding=dp(25),
                spacing=dp(15)
            ),
            size_hint_y=None,
            height=dp(130),
            elevation=8,
            md_bg_color=[0.09, 0.37, 0.73, 1],
            radius=[22]
        )
    
    def create_quick_actions_card(self):
        """Quick Actions with Material Design Icons"""
        actions_grid = MDGridLayout(cols=3, spacing=dp(12), size_hint_y=None, height=dp(110))
        
        actions = [
            ("account-edit", "Edit\nProfile", [0.15, 0.68, 0.38, 1], lambda x: self.edit_profile()),
            ("calendar-check", "My Events", [0.09, 0.37, 0.73, 1], lambda x: self.go_to_my_events()),
            ("shield-lock", "Privacy\nPolicy", [0.8, 0.15, 0.15, 1], lambda x: self.show_privacy_policy())
        ]
        
        for icon, text, color, action in actions:
            action_card = MDCard(
                MDBoxLayout(
                    MDIconButton(
                        icon=icon,
                        icon_size="38sp",
                        theme_icon_color="Custom",
                        icon_color=color,
                        pos_hint={"center_x": 0.5},
                        disabled=True
                    ),
                    MDLabel(
                        text=text,
                        font_style="Caption",
                        halign="center",
                        theme_text_color="Custom",
                        text_color=color,
                        bold=True,
                        size_hint_y=None,
                        height=dp(30)
                    ),
                    orientation="vertical",
                    spacing=dp(2),
                    padding=[dp(6), dp(8), dp(6), dp(8)]
                ),
                elevation=4,
                radius=[15],
                md_bg_color=[1, 1, 1, 1],
                on_release=action
            )
            actions_grid.add_widget(action_card)
        
        return MDCard(
            MDBoxLayout(
                MDLabel(
                    text=" Quick Actions",
                    font_style="H6",
                    theme_text_color="Primary",
                    bold=True,
                    size_hint_y=None,
                    height=dp(32)
                ),
                actions_grid,
                orientation="vertical",
                spacing=dp(15),
                padding=dp(20)
            ),
            size_hint_y=None,
            height=dp(195),
            elevation=5,
            radius=[20],
            md_bg_color=[0.98, 0.99, 1, 1]
        )
    
    def create_events_section(self):
        """Events section"""
        layout = MDBoxLayout(orientation="vertical", spacing=dp(15), size_hint_y=None)
        layout.bind(minimum_height=layout.setter('height'))
        
        header = MDLabel(
            text=" Discover Events",
            font_style="H6",
            theme_text_color="Primary",
            bold=True,
            size_hint_y=None,
            height=dp(40)
        )
        
        self.events_container = MDBoxLayout(
            orientation="vertical",
            spacing=dp(12),
            size_hint_y=None
        )
        self.events_container.bind(minimum_height=self.events_container.setter('height'))
        
        layout.add_widget(header)
        layout.add_widget(self.events_container)
        
        return layout
    
    # ------------------- LOAD EVENTS -------------------
    
    def load_events(self, *args):
        """Load events"""
        self.events_container.clear_widgets()
        self.events_container.add_widget(
            MDLabel(
                text=" Loading events...",
                halign="center",
                theme_text_color="Secondary",
                size_hint_y=None,
                height=dp(50)
            )
        )
        
        excel_file = "events_database.xlsx"
        
        if not os.path.exists(excel_file):
            self.events_container.clear_widgets()
            self.events_container.add_widget(
                MDLabel(
                    text=" No events file found.",
                    halign="center",
                    theme_text_color="Secondary"
                )
            )
            return
        
        try:
            events_df = pd.read_excel(excel_file, sheet_name="Events")
            
            self.events_container.clear_widgets()
            
            if events_df.empty:
                self.events_container.add_widget(
                    MDLabel(
                        text=" No events available.",
                        halign="center",
                        theme_text_color="Secondary"
                    )
                )
                return
            
            displayed = 0
            for _, event in events_df.iterrows():
                if "Status" not in events_df.columns or str(event.get("Status", "Active")).lower() == "active":
                    event_data = event.to_dict()
                    event_card = EventCard(event_data=event_data)
                    self.events_container.add_widget(event_card)
                    displayed += 1
            
            if displayed == 0:
                self.events_container.add_widget(
                    MDLabel(
                        text=" No active events right now.",
                        halign="center",
                        theme_text_color="Secondary"
                    )
                )
        
        except Exception as e:
            self.events_container.clear_widgets()
            self.events_container.add_widget(
                MDLabel(
                    text=f" Error loading events: {e}",
                    halign="center",
                    theme_text_color="Error"
                )
            )
    
    # ------------------- EDIT PROFILE -------------------
    
    def edit_profile(self, *args):
        """Show edit profile dialog"""
        app = App.get_running_app()
        user = app.current_user
        
        name_field = MDTextField(
            hint_text="Full Name",
            text=user.name,
            mode="rectangle",
            size_hint_y=None,
            height=dp(60)
        )
        
        student_id_field = MDTextField(
            hint_text="Student ID",
            text=user.student_id,
            mode="rectangle",
            size_hint_y=None,
            height=dp(60)
        )
        
        department_field = MDTextField(
            hint_text="Department",
            text=user.department,
            mode="rectangle",
            size_hint_y=None,
            height=dp(60)
        )
        
        year_field = MDTextField(
            hint_text="Academic Year",
            text=user.year,
            mode="rectangle",
            size_hint_y=None,
            height=dp(60)
        )
        
        info_label = MDLabel(
            text="Email cannot be changed",
            font_style="Caption",
            theme_text_color="Secondary",
            halign="center",
            size_hint_y=None,
            height=dp(20)
        )
        
        content_box = MDBoxLayout(
            info_label,
            name_field,
            student_id_field,
            department_field,
            year_field,
            orientation="vertical",
            spacing=dp(12),
            size_hint_y=None,
            height=dp(320),
            padding=[dp(10), dp(0), dp(10), dp(0)]
        )
        
        self.edit_profile_dialog = MDDialog(
            title="Edit Your Profile",
            type="custom",
            content_cls=content_box,
            buttons=[
                MDFlatButton(
                    text="CANCEL",
                    on_release=lambda x: self.edit_profile_dialog.dismiss()
                ),
                MDRaisedButton(
                    text="SAVE CHANGES",
                    md_bg_color=[0.15, 0.68, 0.38, 1],
                    on_release=lambda x: self.save_profile_changes(
                        name_field.text,
                        student_id_field.text,
                        department_field.text,
                        year_field.text
                    )
                )
            ]
        )
        
        self.edit_profile_dialog.open()
    
    def save_profile_changes(self, name, student_id, department, year):
        """Save profile changes - FIXED VERSION"""
        app = App.get_running_app()
        user = app.current_user
        
        if not all([name.strip(), student_id.strip(), department.strip(), year.strip()]):
            self.show_error_dialog(" All fields are required!")
            return
        
        try:
            from utils.excel_db import ExcelUserDatabase
            db = ExcelUserDatabase()
            
            success = db.update_user_profile(user.email, {
                'Name': name,
                'Student_ID': student_id,
                'Department': department,
                'Year': year
            })
            
            if success:
                user.name = name
                user.student_id = student_id
                user.department = department
                user.year = year
                
                self.edit_profile_dialog.dismiss()
                self.show_success_dialog(" Profile updated successfully!")
                
                # FIXED: Reset both flags to force complete rebuild
                self._is_built = False
                self._events_loaded = False
                
                # Rebuild UI
                Clock.schedule_once(lambda dt: self.on_enter(), 0.5)
            else:
                self.show_error_dialog("❌ Failed to update profile")
            
        except Exception as e:
            self.show_error_dialog(f"❌ Error updating profile: {str(e)}")
    
    # ------------------- OTHER ACTIONS -------------------
    
    def show_privacy_policy(self, *args):
        privacy_text = """ Privacy Policy & Terms of Use

1. Data Collection:
   • Name, email, student ID, and academic info
   • Event registration data

2. Data Usage:
   • Event management and notifications
   • Analytics to improve campus activities

3. Data Protection:
   • Encrypted passwords (SHA-256)
   • Data not shared with third parties
   • Request data deletion anytime

4. Terms of Use:
   • Valid student registration required
   • No spam or platform misuse
   • Admin can remove inappropriate content

5. Contact:
   • Concerns: admin@campus.edu
   • Last updated: October 2025

By using this platform, you agree to these terms."""
        
        self.dialog = MDDialog(
            title=" Privacy Policy",
            text=privacy_text,
            buttons=[
                MDRaisedButton(
                    text="I UNDERSTAND",
                    md_bg_color=[0.15, 0.68, 0.38, 1],
                    on_release=lambda x: self.dialog.dismiss()
                )
            ]
        )
        self.dialog.open()
    
    def go_to_my_events(self, *args):
        App.get_running_app().sm.current = 'my_events'
    
    def show_profile(self, *args):
        app = App.get_running_app()
        user = app.current_user
        
        self.dialog = MDDialog(
            title=" Your Profile",
            text=f""" Email: {user.email}
 Student ID: {user.student_id}
 Department: {user.department}
 Academic Year: {user.year}
 Interests: {', '.join(user.interests)}""",
            buttons=[
                MDRaisedButton(
                    text="CLOSE",
                    md_bg_color=[0.09, 0.37, 0.73, 1],
                    on_release=lambda x: self.dialog.dismiss()
                )
            ]
        )
        self.dialog.open()
    
    def show_notifications(self, *args):
        self.dialog = MDDialog(
            title=" Notifications",
            text="You have no new notifications.\n\nCheck back later for updates!",
            buttons=[
                MDRaisedButton(
                    text="CLOSE",
                    md_bg_color=[0.09, 0.37, 0.73, 1],
                    on_release=lambda x: self.dialog.dismiss()
                )
            ]
        )
        self.dialog.open()
    
    def show_success_dialog(self, message):
        dialog = MDDialog(
            title=" Success",
            text=message,
            buttons=[
                MDRaisedButton(
                    text="OK",
                    md_bg_color=[0.15, 0.68, 0.38, 1],
                    on_release=lambda x: dialog.dismiss()
                )
            ]
        )
        dialog.open()
    
    def show_error_dialog(self, message):
        dialog = MDDialog(
            title=" Error",
            text=message,
            buttons=[
                MDRaisedButton(
                    text="OK",
                    md_bg_color=[0.91, 0.35, 0.35, 1],
                    on_release=lambda x: dialog.dismiss()
                )
            ]
        )
        dialog.open()
    
    def logout(self, *args):
        """Logout and reset"""
        app = App.get_running_app()
        app.current_user = None
        self._is_built = False
        self._events_loaded = False
        app.sm.current = 'home'
