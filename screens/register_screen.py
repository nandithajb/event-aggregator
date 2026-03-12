# screens/register_screen.py

from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField
from kivy.uix.button import Button
from kivymd.uix.toolbar import MDTopAppBar
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.dialog import MDDialog
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.selectioncontrol import MDCheckbox
from kivymd.uix.button import MDRaisedButton, MDFlatButton, MDIconButton
from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp
import re


class RegisterScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.dialog = None
        self.selected_interests = set()
        self.step = 1
        self.total_steps = 3

    def on_enter(self):
        self.clear_widgets()
        self.md_bg_color = [0.94, 0.95, 0.97, 1]
        
        main_layout = MDBoxLayout(orientation="vertical")
        
        toolbar = MDTopAppBar(
            title="Student Registration",
            left_action_items=[["arrow-left", lambda x: self.go_back()]],
            right_action_items=[["help-circle-outline", lambda x: self.show_help()]],
            elevation=0,
            md_bg_color=[0.09, 0.37, 0.73, 1]
        )
        
        progress_section = self.create_modern_progress()
        
        scroll = MDScrollView()
        content = MDBoxLayout(
            orientation="vertical",
            spacing=dp(20),
            size_hint_y=None,
            padding=[dp(20), dp(10), dp(20), dp(20)]
        )
        content.bind(minimum_height=content.setter('height'))
        
        content.add_widget(self.create_hero_banner())
        content.add_widget(self.create_current_step_form())
        content.add_widget(self.create_navigation_section())
        
        scroll.add_widget(content)
        
        main_layout.add_widget(toolbar)
        main_layout.add_widget(progress_section)
        main_layout.add_widget(scroll)
        
        self.add_widget(main_layout)
    
    def create_modern_progress(self):
        """Ultra-modern progress indicator"""
        container = MDBoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(95),
            padding=[dp(25), dp(15), dp(25), dp(12)]
        )
        
        steps_layout = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(0),
            size_hint_y=None,
            height=dp(55)
        )
        
        step_labels = ["Personal Info", "Your Interests", "Account Setup"]
        
        for i in range(1, self.total_steps + 1):
            is_active = i <= self.step
            is_current = i == self.step
            
            circle_box = MDBoxLayout(orientation="vertical", spacing=dp(6))
            
            if is_current:
                bg_color = [0.09, 0.37, 0.73, 1]
                text_color = [1, 1, 1, 1]
                elevation = 8
                circle_size = dp(52)
            elif is_active:
                bg_color = [0.15, 0.68, 0.38, 1]
                text_color = [1, 1, 1, 1]
                elevation = 6
                circle_size = dp(48)
            else:
                bg_color = [0.85, 0.85, 0.85, 1]
                text_color = [0.5, 0.5, 0.5, 1]
                elevation = 2
                circle_size = dp(44)
            
            circle = MDCard(
                MDLabel(
                    text=str(i) if not is_active or is_current else "✓",
                    font_style="H6",
                    theme_text_color="Custom",
                    text_color=text_color,
                    halign="center",
                    valign="center",
                    bold=True
                ),
                size_hint=(None, None),
                size=(circle_size, circle_size),
                md_bg_color=bg_color,
                radius=[circle_size/2],
                elevation=elevation,
                pos_hint={'center_x': 0.5}
            )
            circle_box.add_widget(circle)
            
            label = MDLabel(
                text=step_labels[i-1],
                font_style="Caption",
                theme_text_color="Custom",
                text_color=[0.3, 0.3, 0.3, 1] if is_active else [0.6, 0.6, 0.6, 1],
                halign="center",
                size_hint_y=None,
                height=dp(20),
                bold=is_current
            )
            circle_box.add_widget(label)
            
            steps_layout.add_widget(circle_box)
            
            if i < self.total_steps:
                line_color = [0.15, 0.68, 0.38, 1] if i < self.step else [0.85, 0.85, 0.85, 1]
                connector = MDCard(
                    size_hint=(0.15, None),
                    height=dp(4),
                    md_bg_color=line_color,
                    radius=[2],
                    elevation=0,
                    pos_hint={'center_y': 0.32}
                )
                steps_layout.add_widget(connector)
        
        container.add_widget(steps_layout)
        
        progress_text = MDLabel(
            text=f"Step {self.step} of {self.total_steps}",
            font_style="Caption",
            theme_text_color="Custom",
            text_color=[0.09, 0.37, 0.73, 1],
            halign="center",
            bold=True,
            size_hint_y=None,
            height=dp(22)
        )
        container.add_widget(progress_text)
        
        return MDCard(
            container,
            size_hint_y=None,
            height=dp(95),
            elevation=4,
            radius=[0, 0, 25, 25],
            md_bg_color=[1, 1, 1, 1]
        )
    
    def create_hero_banner(self):
        """Beautiful gradient hero banner"""
        step_info = {
            1: (" Welcome!", "Let's start with your basic information", [0.09, 0.37, 0.73, 1]),
            2: (" Your Interests", "Tell us what you're passionate about", [0.62, 0.28, 0.91, 1]),
            3: (" Almost There!", "Create your secure login credentials", [0.15, 0.68, 0.38, 1])
        }
        
        title, desc, color = step_info[self.step]
        
        banner_layout = MDBoxLayout(
            orientation="vertical",
            spacing=dp(10),
            padding=[dp(30), dp(25), dp(30), dp(25)],
            size_hint_y=None,
            height=dp(130)
        )
        
        banner_layout.add_widget(
            MDLabel(
                text=title,
                font_style="H3",
                theme_text_color="Custom",
                text_color=[1, 1, 1, 1],
                halign="center",
                bold=True,
                size_hint_y=None,
                height=dp(48)
            )
        )
        
        banner_layout.add_widget(
            MDLabel(
                text=desc,
                font_style="Subtitle1",
                theme_text_color="Custom",
                text_color=[1, 1, 1, 0.95],
                halign="center",
                size_hint_y=None,
                height=dp(32)
            )
        )
        
        return MDCard(
            banner_layout,
            size_hint_y=None,
            height=dp(130),
            elevation=10,
            radius=[25],
            md_bg_color=color
        )
    
    def create_current_step_form(self):
        """Create form based on current step"""
        if self.step == 1:
            return self.create_step1_personal_info()
        elif self.step == 2:
            return self.create_step2_interests()
        else:
            return self.create_step3_credentials()
    
    def create_step1_personal_info(self):
        """Step 1: Modern personal information form WITH EMAIL VALIDATION"""
        form_layout = MDBoxLayout(
            orientation="vertical",
            spacing=dp(16),
            padding=[dp(24), dp(20), dp(24), dp(20)],
            size_hint_y=None
        )
        form_layout.bind(minimum_height=form_layout.setter('height'))
        
        # Name field
        self.full_name_field = self.create_modern_textfield("Full Name", "Enter your full name")
        form_layout.add_widget(self.full_name_field)
        
        # Student ID field
        self.student_id_field = self.create_modern_textfield("Student ID", "Your college ID")
        form_layout.add_widget(self.student_id_field)
        
        # EMAIL WITH VALIDATION
        self.email_address_field = MDTextField(
            hint_text="Email Address",
            helper_text="Must be valid email (@gmail.com or @college.edu)",
            helper_text_mode="persistent",
            mode="rectangle",
            line_color_focus=[0.09, 0.37, 0.73, 1],
            size_hint_y=None,
            height=dp(72)
        )
        self.email_address_field.bind(text=self.validate_email_realtime)
        form_layout.add_widget(self.email_address_field)
        
        # Department field
        self.department_field = self.create_modern_textfield("Department", "e.g., Computer Science")
        form_layout.add_widget(self.department_field)
        
        # Year field
        self.year_field = self.create_modern_textfield("Academic Year", "e.g., 3rd Year")
        form_layout.add_widget(self.year_field)
        
        # Info card
        info_card = MDCard(
            MDBoxLayout(
                MDLabel(
                    text="",
                    font_style="H6",
                    theme_text_color="Custom",
                    text_color=[0.09, 0.37, 0.73, 1],
                    size_hint_x=0.12,
                    halign="center"
                ),
                MDLabel(
                    text="Use your official college email for verification",
                    font_style="Caption",
                    theme_text_color="Secondary",
                    size_hint_x=0.88
                ),
                orientation="horizontal",
                padding=dp(14),
                spacing=dp(8)
            ),
            size_hint_y=None,
            height=dp(56),
            md_bg_color=[0.93, 0.96, 1, 1],
            radius=[14],
            elevation=0
        )
        form_layout.add_widget(info_card)
        
        return MDCard(
            form_layout,
            size_hint_y=None,
            height=dp(560),
            elevation=6,
            radius=[22],
            md_bg_color=[1, 1, 1, 1]
        )
    
    def validate_email_realtime(self, instance, value):
        """Real-time email validation"""
        email = value.strip().lower()
        
        if not email:
            return
        
        # Email regex pattern
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if not re.match(email_pattern, email):
            self.email_address_field.error = True
            self.email_address_field.helper_text = "❌ Invalid email format"
            return
        
        # Check valid domains
        valid_domains = ['gmail.com', 'college.edu', 'university.edu', 'edu', 'ac.in']
        domain = email.split('@')[-1]
        
        if any(domain.endswith(valid) for valid in valid_domains):
            self.email_address_field.error = False
            self.email_address_field.helper_text = " Valid email"
        else:
            self.email_address_field.error = True
            self.email_address_field.helper_text = " Must be @gmail.com or college domain"
    
    def create_step2_interests(self):
        """Step 2: Beautiful interest selection - FIXED NO OVERLAPPING"""
        form_layout = MDBoxLayout(
            orientation="vertical",
            spacing=dp(14),
            padding=[dp(24), dp(18), dp(24), dp(18)],
            size_hint_y=None
        )
        form_layout.bind(minimum_height=form_layout.setter('height'))
        
        # Title
        form_layout.add_widget(
            MDLabel(
                text="Select Your Interests",
                font_style="H6",
                theme_text_color="Primary",
                halign="center",
                bold=True,
                size_hint_y=None,
                height=dp(32)
            )
        )
        
        # Description
        form_layout.add_widget(
            MDLabel(
                text="(Tap multiple cards to select)",
                font_style="Caption",
                theme_text_color="Hint",
                halign="center",
                size_hint_y=None,
                height=dp(18)
            )
        )
        
        # Interests grid - BEAUTIFUL & NO OVERLAP
        interests_grid = self.create_beautiful_interests_grid()
        form_layout.add_widget(interests_grid)
        
        # Selection counter
        count_card = MDCard(
            MDBoxLayout(
                MDLabel(
                    text="✓",
                    font_style="H5",
                    theme_text_color="Custom",
                    text_color=[0.15, 0.68, 0.38, 1],
                    size_hint_x=0.12,
                    halign="center",
                    valign="center"
                ),
                MDLabel(
                    text=f"{len(self.selected_interests)} interest{'s' if len(self.selected_interests) != 1 else ''} selected",
                    font_style="Body1",
                    theme_text_color="Custom",
                    text_color=[0.15, 0.68, 0.38, 1],
                    bold=True,
                    valign="center",
                    size_hint_x=0.88
                ),
                orientation="horizontal",
                padding=dp(12)
            ),
            size_hint_y=None,
            height=dp(52),
            md_bg_color=[0.9, 0.98, 0.92, 1],
            radius=[14],
            elevation=2
        )
        form_layout.add_widget(count_card)
        
        return MDCard(
            form_layout,
            size_hint_y=None,
            height=dp(620),  # PERFECT HEIGHT
            elevation=6,
            radius=[22],
            md_bg_color=[1, 1, 1, 1]
        )
    
    def create_step3_credentials(self):
        """Step 3: Account security"""
        form_layout = MDBoxLayout(
            orientation="vertical",
            spacing=dp(18),
            padding=[dp(28), dp(25), dp(28), dp(25)],
            size_hint_y=None
        )
        form_layout.bind(minimum_height=form_layout.setter('height'))
        
        self.password_field = self.create_modern_textfield("Password", "Minimum 6 characters", password=True)
        form_layout.add_widget(self.password_field)
        
        self.confirm_password_field = self.create_modern_textfield("Confirm Password", "Re-enter password", password=True)
        form_layout.add_widget(self.confirm_password_field)
        
        self.terms_checkbox = MDCheckbox(
            size_hint=(None, None),
            size=(dp(36), dp(36)),
            active=False
        )
        
        terms_card = MDCard(
            MDBoxLayout(
                self.terms_checkbox,
                MDLabel(
                    text="I agree to the Terms of Service and Privacy Policy",
                    font_style="Body2",
                    theme_text_color="Secondary"
                ),
                orientation="horizontal",
                spacing=dp(12),
                padding=dp(18)
            ),
            size_hint_y=None,
            height=dp(72),
            md_bg_color=[0.98, 0.98, 0.98, 1],
            radius=[15],
            elevation=0
        )
        form_layout.add_widget(terms_card)
        
        benefits_layout = MDBoxLayout(
            orientation="vertical",
            padding=[dp(20), dp(18), dp(20), dp(18)],
            spacing=dp(12),
            size_hint_y=None,
            height=dp(160)
        )
        
        benefits_layout.add_widget(
            MDLabel(
                text=" Your Account Benefits",
                font_style="H6",
                theme_text_color="Custom",
                text_color=[0.62, 0.28, 0.91, 1],
                bold=True,
                size_hint_y=None,
                height=dp(32)
            )
        )
        
        benefits = [
            " Personalized event recommendations",
            " Smart notification reminders",
            " One-click event registration",
            " Secure data protection"
        ]
        
        for benefit in benefits:
            benefits_layout.add_widget(
                MDLabel(
                    text=benefit,
                    font_style="Body2",
                    theme_text_color="Secondary",
                    size_hint_y=None,
                    height=dp(24)
                )
            )
        
        benefits_card = MDCard(
            benefits_layout,
            size_hint_y=None,
            height=dp(160),
            md_bg_color=[0.97, 0.95, 1, 1],
            radius=[18],
            elevation=2
        )
        form_layout.add_widget(benefits_card)
        
        return MDCard(
            form_layout,
            size_hint_y=None,
            height=dp(540),
            elevation=6,
            radius=[22],
            md_bg_color=[1, 1, 1, 1]
        )
    
    def create_modern_textfield(self, hint, helper, password=False):
        """Create beautiful modern text field"""
        return MDTextField(
            hint_text=hint,
            helper_text=helper,
            helper_text_mode="on_focus",
            mode="rectangle",
            line_color_focus=[0.09, 0.37, 0.73, 1],
            size_hint_y=None,
            height=dp(66),
            password=password
        )
    
    def create_beautiful_interests_grid(self):
        """BEAUTIFUL interests with COLORED ICONS - NO OVERLAPPING"""
        
        interests = [
            ("soccer", "Sports", [0.15, 0.68, 0.38, 1]),
            ("briefcase", "Placement", [0.95, 0.55, 0.15, 1]),
            ("account-group", "Social", [0.62, 0.28, 0.91, 1]),
            ("bullseye-arrow", "Clubs", [0.91, 0.35, 0.35, 1]),
            ("trophy", "Competitions", [1, 0.68, 0.08, 1]),
            ("book-open-variant", "Academic", [0.25, 0.65, 0.85, 1]),
            ("laptop", "Technical", [0.09, 0.37, 0.73, 1]),
            ("drama-masks", "Cultural", [0.91, 0.28, 0.55, 1])
        ]
        
        grid = MDGridLayout(
            cols=2,
            spacing=dp(12),
            size_hint_y=None,
            height=dp(430),  # FIXED - No overlap
            padding=[dp(0), dp(0), dp(0), dp(0)]
        )
        
        for icon, interest, color in interests:
            is_selected = interest in self.selected_interests
            
            card_content = MDBoxLayout(
                orientation="vertical",
                spacing=dp(4),
                padding=[dp(6), dp(8), dp(6), dp(8)]
            )
            
            # Colored icon circle
            icon_circle = MDCard(
                MDIconButton(
                    icon=icon,
                    icon_size="32sp",
                    theme_icon_color="Custom",
                    icon_color=[1, 1, 1, 1],
                    pos_hint={"center_x": 0.5, "center_y": 0.5},
                    disabled=True
                ),
                size_hint=(None, None),
                size=(dp(48), dp(48)),
                md_bg_color=color if not is_selected else [0.15, 0.68, 0.38, 1],
                radius=[24],
                elevation=4,
                pos_hint={'center_x': 0.5}
            )
            card_content.add_widget(icon_circle)
            
            # Interest name
            card_content.add_widget(
                MDLabel(
                    text=interest,
                    font_style="Body2",
                    halign="center",
                    bold=True,
                    theme_text_color="Custom",
                    text_color=color if not is_selected else [0.15, 0.68, 0.38, 1],
                    size_hint_y=None,
                    height=dp(20),
                    shorten=False
                )
            )
            
            # Status
            status_text = "Selected" if is_selected else "Tap to select"
            status_color = [0.15, 0.68, 0.38, 1] if is_selected else [0.7, 0.7, 0.7, 1]
            
            card_content.add_widget(
                MDLabel(
                    text=status_text,
                    font_style="Caption",
                    halign="center",
                    theme_text_color="Custom",
                    text_color=status_color,
                    size_hint_y=None,
                    height=dp(16)
                )
            )
            
            if is_selected:
                bg_color = [0.9, 0.98, 0.92, 1]
                elevation = 8
            else:
                bg_color = [1, 1, 1, 1]
                elevation = 3
            
            card = MDCard(
                card_content,
                size_hint_y=None,
                height=dp(100),
                elevation=elevation,
                radius=[15],
                md_bg_color=bg_color,
                on_release=lambda x, i=interest: self.toggle_interest(i)
            )
            
            grid.add_widget(card)
        
        return grid
    
    def toggle_interest(self, interest):
        """Toggle interest selection"""
        if interest in self.selected_interests:
            self.selected_interests.remove(interest)
        else:
            self.selected_interests.add(interest)
        self.on_enter()
    
    def create_navigation_section(self):
        """Create premium navigation buttons"""
        nav_layout = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(16),
            padding=[dp(22), dp(18), dp(22), dp(18)],
            size_hint_y=None,
            height=dp(95)
        )
        
        if self.step > 1:
            back_btn = MDRaisedButton(
                text=" Back",
                size_hint_x=0.35,
                size_hint_y=None,
                height=dp(56),
                md_bg_color=[0.5, 0.5, 0.5, 1],
                elevation=4,
                on_release=self.previous_step
            )
            nav_layout.add_widget(back_btn)
        else:
            nav_layout.add_widget(MDLabel(size_hint_x=0.35))
        
        if self.step < self.total_steps:
            next_btn = MDRaisedButton(
                text="Next Step ",
                size_hint_x=0.65,
                size_hint_y=None,
                height=dp(56),
                md_bg_color=[0.09, 0.37, 0.73, 1],
                elevation=6,
                on_release=self.next_step
            )
        else:
            next_btn = MDRaisedButton(
                text=" Create Account",
                size_hint_x=0.65,
                size_hint_y=None,
                height=dp(56),
                md_bg_color=[0.15, 0.68, 0.38, 1],
                elevation=8,
                on_release=self.complete_registration
            )
        
        nav_layout.add_widget(next_btn)
        
        return MDCard(
            nav_layout,
            size_hint_y=None,
            height=dp(95),
            elevation=8,
            radius=[22],
            md_bg_color=[1, 1, 1, 1]
        )
    
    def next_step(self, *args):
        """Move to next step"""
        if self.validate_current_step():
            self.step += 1
            self.on_enter()
    
    def previous_step(self, *args):
        """Move to previous step"""
        self.step -= 1
        self.on_enter()
    
    def validate_current_step(self):
        """Enhanced validation with EMAIL CHECK"""
        if self.step == 1:
            # Check all fields filled
            fields = [self.full_name_field, self.student_id_field, self.email_address_field, 
                     self.department_field, self.year_field]
            if not all(field.text.strip() for field in fields):
                self.show_error("Please fill all required fields")
                return False
            
            # EMAIL VALIDATION
            email = self.email_address_field.text.strip().lower()
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            
            if not re.match(email_pattern, email):
                self.show_error("Please enter a valid email address")
                return False
            
            valid_domains = ['gmail.com', 'college.edu', 'university.edu', 'edu', 'ac.in']
            domain = email.split('@')[-1]
            
            if not any(domain.endswith(valid) for valid in valid_domains):
                self.show_error("Email must be @gmail.com or a valid college domain")
                return False
                
        elif self.step == 2:
            if len(self.selected_interests) == 0:
                self.show_error("Please select at least one interest")
                return False
        else:
            if not self.password_field.text.strip():
                self.show_error("Please enter a password")
                return False
            if self.password_field.text != self.confirm_password_field.text:
                self.show_error("Passwords do not match")
                return False
            if len(self.password_field.text) < 6:
                self.show_error("Password must be at least 6 characters")
                return False
            if not self.terms_checkbox.active:
                self.show_error("Please accept the terms and conditions")
                return False
        return True
    
    def complete_registration(self, *args):
        """Complete registration"""
        if not self.validate_current_step():
            return
        
        try:
            from utils.excel_db import ExcelUserDatabase
            
            excel_db = ExcelUserDatabase()
            success, message = excel_db.register_user(
                name=self.full_name_field.text.strip(),
                student_id=self.student_id_field.text.strip(),
                email=self.email_address_field.text.strip().lower(),
                department=self.department_field.text.strip(),
                year=self.year_field.text.strip(),
                password=self.password_field.text.strip(),
                interests=list(self.selected_interests)
            )
            
            if success:
                self.show_success()
            else:
                self.show_error(f"Registration failed: {message}")
                
        except Exception as e:
            self.show_error(f"System error: {str(e)}")
    
    def show_success(self):
        """Show success dialog"""
        self.dialog = MDDialog(
            title=" Registration Successful!",
            text=f"""Welcome to Event Aggregator!

 {self.full_name_field.text}
 {self.student_id_field.text}
 {self.email_address_field.text}
 {self.department_field.text}
 {len(self.selected_interests)} interests

Redirecting to login...""",
            buttons=[
                MDRaisedButton(
                    text="Login Now",
                    md_bg_color=[0.15, 0.68, 0.38, 1],
                    on_release=self.go_to_login
                )
            ],
        )
        self.dialog.open()
        Clock.schedule_once(lambda dt: self.go_to_login(), 3)
    
    def show_error(self, message):
        """Show error dialog"""
        self.dialog = MDDialog(
            title=" Error",
            text=message,
            buttons=[
                MDRaisedButton(
                    text="OK",
                    md_bg_color=[0.91, 0.35, 0.35, 1],
                    on_release=lambda x: self.dialog.dismiss()
                )
            ],
        )
        self.dialog.open()
    
    def show_help(self, *args):
        """Show help dialog"""
        help_texts = {
            1: "Enter your accurate personal information.\nUse your official college email (@college.edu) or Gmail.",
            2: "Select interests to personalize your event recommendations.\nYou can change these later in settings.",
            3: "Create a strong password (minimum 6 characters).\nAccept terms and conditions to complete registration."
        }
        
        self.dialog = MDDialog(
            title=f" Help - Step {self.step}",
            text=help_texts[self.step],
            buttons=[
                MDRaisedButton(
                    text="Got it!",
                    md_bg_color=[0.09, 0.37, 0.73, 1],
                    on_release=lambda x: self.dialog.dismiss()
                )
            ],
        )
        self.dialog.open()
    
    def go_to_login(self, *args):
        """Navigate to login"""
        if self.dialog:
            self.dialog.dismiss()
        App.get_running_app().sm.current = 'login'
    
    def go_back(self, *args):
        """Navigate back to home"""
        App.get_running_app().sm.current = 'home'
