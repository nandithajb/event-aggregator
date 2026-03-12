# screens/home_screen.py

from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.floatlayout import MDFloatLayout
from kivy.uix.button import Button
from kivy.uix.image import AsyncImage
from kivy.metrics import dp
from kivy.app import App
from kivy.graphics import Color, Rectangle
from utils.excel_db import ExcelUserDatabase


class HomeScreen(MDScreen):
    
    def on_enter(self):
        self.clear_widgets()
        self.md_bg_color = [0.95, 0.96, 0.98, 1]  # Light background
        
        # Add background pattern
        with self.canvas.before:
            Color(0.93, 0.94, 0.96, 1)
            self.bg_rect = Rectangle(pos=self.pos, size=self.size)
        self.bind(pos=self.update_bg, size=self.update_bg)
        
        main_layout = MDFloatLayout()
        
        top_section = self.create_curved_header()
        content_section = self.create_content_section()
        
        main_layout.add_widget(top_section)
        main_layout.add_widget(content_section)
        
        self.add_widget(main_layout)
    
    def update_bg(self, *args):
        """Update background rectangle"""
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def create_curved_header(self):
        """Modern header with full-width image banner"""
        header_card = MDCard(
            size_hint=(1, 0.4),
            pos_hint={'x': 0, 'top': 1},
            md_bg_color=[0.11, 0.37, 0.73, 1],  # Bright blue
            radius=[0, 0, 30, 30],
            elevation=12
        )
        
        overlay = MDBoxLayout(
            orientation="vertical",
            spacing=dp(0)
        )
        
        # ========== BANNER IMAGE - TESTED & WORKING URLS ==========
        # Choose one of these working URLs or use local file:
        
        # OPTION 1: Use online image (requires internet)
        image_source = "https://images.pexels.com/photos/1454360/pexels-photo-1454360.jpeg?auto=compress&cs=tinysrgb&w=1400"
        
        # OPTION 2: Use local image (recommended - no internet needed)
        # Uncomment this and create the file:
        # image_source = "assets/images/banner.jpg"
        
        banner_image = AsyncImage(
            source=image_source,
            fit_mode="cover",
            size_hint=(1, 0.55),
            nocache=True
        )
        
        
        # Text overlay section
        text_section = MDBoxLayout(
            orientation="vertical",
            padding=[dp(25), dp(20), dp(25), dp(20)],
            spacing=dp(8),
            size_hint=(1, 0.45)
        )
        
        # App title
        title_label = MDLabel(
            text="Event Aggregator",
            font_style="H3",
            theme_text_color="Custom",
            text_color=[1, 1, 1, 1],
            halign="center",
            bold=True,
            size_hint_y=None,
            height=dp(45)
        )
        
        # Tagline
        tagline = MDLabel(
            text="Your Campus Events Hub - Connect, Engage, Participate",
            font_style="Subtitle1",
            theme_text_color="Custom",
            text_color=[1, 1, 1, 0.95],
            halign="center",
            size_hint_y=None,
            height=dp(35)
        )
        
        text_section.add_widget(title_label)
        text_section.add_widget(tagline)
        
        overlay.add_widget(banner_image)
        overlay.add_widget(text_section)
        
        header_card.add_widget(overlay)
        return header_card
    
    def create_content_section(self):
        """Scrollable content area"""
        scroll = MDScrollView(
            size_hint=(0.95, 0.57),
            pos_hint={'center_x': 0.5, 'y': 0.02}
        )
        
        content = MDBoxLayout(
            orientation="vertical",
            spacing=dp(18),
            size_hint_y=None,
            padding=[dp(10), dp(10), dp(10), dp(20)]
        )
        
        content.bind(minimum_height=content.setter('height'))
        
        # Add cards
        content.add_widget(self.create_student_card())
        content.add_widget(self.create_admin_card())
        content.add_widget(self.create_events_preview())
        
        scroll.add_widget(content)
        return scroll
    
    def create_student_card(self):
        """Beautiful student portal card"""
        card = MDCard(
            size_hint_y=None,
            height=dp(160),
            elevation=8,
            radius=[20],
            md_bg_color=[1, 1, 1, 1]
        )
        
        main_box = MDBoxLayout(
            orientation="horizontal",
            padding=dp(20),
            spacing=dp(18)
        )
        
        # Left: Icon + Info
        left_box = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(15),
            size_hint_x=0.65
        )
        
        # Student icon
        icon_container = MDCard(
            AsyncImage(
                source="https://img.icons8.com/color/96/student-male--v1.png",
                size_hint=(None, None),
                size=(dp(60), dp(60)),
                pos_hint={'center_x': 0.5, 'center_y': 0.5}
            ),
            size_hint=(None, None),
            size=(dp(75), dp(75)),
            md_bg_color=[0.93, 0.95, 1, 1],
            radius=[18],
            elevation=4,
            pos_hint={'center_y': 0.5}
        )
        
        # Info text
        info_box = MDBoxLayout(
            orientation="vertical",
            spacing=dp(8)
        )
        
        title = MDLabel(
            text="Student Portal",
            font_style="H6",
            theme_text_color="Custom",
            text_color=[0.11, 0.37, 0.73, 1],
            bold=True,
            size_hint_y=None,
            height=dp(28)
        )
        
        features = MDLabel(
            text="• Discover exciting campus events\n• Register with one click\n• Track your participation",
            font_style="Caption",
            theme_text_color="Secondary",
            size_hint_y=None,
            height=dp(60)
        )
        
        info_box.add_widget(title)
        info_box.add_widget(features)
        
        left_box.add_widget(icon_container)
        left_box.add_widget(info_box)
        
        # Right: Buttons
        button_box = MDBoxLayout(
            orientation="vertical",
            spacing=dp(12),
            size_hint_x=0.35
        )
        
        register_btn = Button(
            text="Register",
            size_hint_y=None,
            height=dp(48),
            background_color=[0.15, 0.68, 0.38, 1],  # Green
            color=[1, 1, 1, 1],
            font_size="15sp",
            bold=True,
            background_normal='',
            on_release=self.go_to_student_register
        )
        
        login_btn = Button(
            text="Login",
            size_hint_y=None,
            height=dp(48),
            background_color=[0.11, 0.37, 0.73, 1],  # Blue
            color=[1, 1, 1, 1],
            font_size="15sp",
            bold=True,
            background_normal='',
            on_release=self.go_to_student_login
        )
        
        button_box.add_widget(register_btn)
        button_box.add_widget(login_btn)
        
        main_box.add_widget(left_box)
        main_box.add_widget(button_box)
        
        card.add_widget(main_box)
        return card
    
    def create_admin_card(self):
        """Beautiful admin dashboard card"""
        card = MDCard(
            size_hint_y=None,
            height=dp(160),
            elevation=8,
            radius=[20],
            md_bg_color=[1, 1, 1, 1]
        )
        
        main_box = MDBoxLayout(
            orientation="horizontal",
            padding=dp(20),
            spacing=dp(18)
        )
        
        # Left: Icon + Info
        left_box = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(15),
            size_hint_x=0.65
        )
        
        # Admin icon
        icon_container = MDCard(
            AsyncImage(
                source="https://img.icons8.com/color/96/admin-settings-male.png",
                size_hint=(None, None),
                size=(dp(60), dp(60)),
                pos_hint={'center_x': 0.5, 'center_y': 0.5}
            ),
            size_hint=(None, None),
            size=(dp(75), dp(75)),
            md_bg_color=[1, 0.94, 0.94, 1],
            radius=[18],
            elevation=4,
            pos_hint={'center_y': 0.5}
        )
        
        # Info text
        info_box = MDBoxLayout(
            orientation="vertical",
            spacing=dp(8)
        )
        
        title = MDLabel(
            text="Admin Dashboard",
            font_style="H6",
            theme_text_color="Custom",
            text_color=[0.8, 0.15, 0.15, 1],
            bold=True,
            size_hint_y=None,
            height=dp(28)
        )
        
        features = MDLabel(
            text="• Create & manage events\n• View analytics & registrations\n• Automated notifications",
            font_style="Caption",
            theme_text_color="Secondary",
            size_hint_y=None,
            height=dp(60)
        )
        
        info_box.add_widget(title)
        info_box.add_widget(features)
        
        left_box.add_widget(icon_container)
        left_box.add_widget(info_box)
        
        # Right: Button + Note
        right_box = MDBoxLayout(
            orientation="vertical",
            spacing=dp(8),
            size_hint_x=0.35
        )
        
        admin_btn = Button(
            text="Admin Login",
            size_hint_y=None,
            height=dp(55),
            background_color=[0.8, 0.15, 0.15, 1],  # Red
            color=[1, 1, 1, 1],
            font_size="15sp",
            bold=True,
            background_normal='',
            on_release=self.go_to_admin_login
        )
        
        note = MDLabel(
            text="Authorized Personnel Only",
            font_style="Caption",
            theme_text_color="Secondary",
            halign="center",
            size_hint_y=None,
            height=dp(30)
        )
        
        right_box.add_widget(admin_btn)
        right_box.add_widget(note)
        
        main_box.add_widget(left_box)
        main_box.add_widget(right_box)
        
        card.add_widget(main_box)
        return card
    
    def create_events_preview(self):
        """Trending events section"""
        db = ExcelUserDatabase()
        events = []
        
        try:
            if hasattr(db, "get_upcoming_events"):
                events = db.get_upcoming_events()
        except:
            pass
        
        container = MDCard(
            size_hint_y=None,
            height=dp(340),
            radius=[20],
            elevation=6,
            md_bg_color=[1, 1, 1, 1]
        )
        
        box = MDBoxLayout(
            orientation="vertical",
            spacing=dp(12),
            padding=dp(20)
        )
        
        # Header
        header_box = MDBoxLayout(
            orientation="vertical",
            spacing=dp(5),
            size_hint_y=None,
            height=dp(55)
        )
        
        title = MDLabel(
            text="Trending Events",
            font_style="H6",
            theme_text_color="Custom",
            text_color=[0.11, 0.37, 0.73, 1],
            bold=True,
            size_hint_y=None,
            height=dp(30)
        )
        
        subtitle = MDLabel(
            text="See what's happening on campus",
            font_style="Caption",
            theme_text_color="Secondary",
            size_hint_y=None,
            height=dp(20)
        )
        
        header_box.add_widget(title)
        header_box.add_widget(subtitle)
        box.add_widget(header_box)
        
        # Events scroll
        events_scroll = MDScrollView(size_hint_y=1)
        events_container = MDBoxLayout(
            orientation="vertical",
            spacing=dp(10),
            size_hint_y=None
        )
        events_container.bind(minimum_height=events_container.setter('height'))
        
        if not events:
            placeholder = MDCard(
                MDBoxLayout(
                    MDLabel(
                        text="No upcoming events",
                        halign="center",
                        theme_text_color="Secondary",
                        font_style="Body1"
                    ),
                    MDLabel(
                        text="Check back soon!",
                        halign="center",
                        theme_text_color="Hint",
                        font_style="Caption"
                    ),
                    orientation="vertical",
                    spacing=dp(5),
                    padding=dp(20)
                ),
                size_hint_y=None,
                height=dp(90),
                md_bg_color=[0.97, 0.98, 1, 1],
                radius=[15],
                elevation=2
            )
            events_container.add_widget(placeholder)
        else:
            for ev in events[:10]:
                event_mini_card = MDCard(
                    MDBoxLayout(
                        # Event icon
                        MDCard(
                            MDLabel(
                                text="EVENT",
                                font_style="Caption",
                                halign="center",
                                bold=True,
                                theme_text_color="Custom",
                                text_color=[0.11, 0.37, 0.73, 1]
                            ),
                            size_hint=(None, None),
                            size=(dp(55), dp(55)),
                            md_bg_color=[0.93, 0.95, 1, 1],
                            radius=[12],
                            pos_hint={'center_y': 0.5}
                        ),
                        # Event info
                        MDBoxLayout(
                            MDLabel(
                                text=str(ev.get('Title', 'Untitled Event'))[:35],
                                font_style="Subtitle2",
                                bold=True,
                                theme_text_color="Primary",
                                size_hint_y=None,
                                height=dp(25)
                            ),
                            MDLabel(
                                text=f"{ev.get('Date', 'TBA')} • {ev.get('Venue', 'TBA')}",
                                font_style="Caption",
                                theme_text_color="Secondary",
                                size_hint_y=None,
                                height=dp(20)
                            ),
                            orientation="vertical",
                            spacing=dp(3)
                        ),
                        orientation="horizontal",
                        spacing=dp(12),
                        padding=dp(12)
                    ),
                    size_hint_y=None,
                    height=dp(75),
                    md_bg_color=[0.98, 0.99, 1, 1],
                    radius=[12],
                    elevation=3
                )
                events_container.add_widget(event_mini_card)
        
        events_scroll.add_widget(events_container)
        box.add_widget(events_scroll)
        
        container.add_widget(box)
        return container
    
    # ---------------- NAVIGATION ----------------
    
    def go_to_student_register(self, *args):
        App.get_running_app().sm.current = 'register'
    
    def go_to_student_login(self, *args):
        App.get_running_app().sm.current = 'login'
    
    def go_to_admin_login(self, *args):
        App.get_running_app().sm.current = 'admin_login'
