#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
💻 نظام إدارة محل الهواتف والأكسسوارات - المحلي 100%
Local Shop Management System - Phones & Accessories
"""

import sys
import os
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QLineEdit, QMessageBox)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QIcon

from database import init_database, verify_user, create_connection
from backup import create_compressed_backup, list_backups
from config import *

class LoginWindow(QMainWindow):
    """نافذة تسجيل الدخول"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🔐 تسجيل الدخول - نظام الإدارة")
        self.setGeometry(100, 100, 500, 400)
        self.setStyleSheet(f"background-color: {THEME_COLOR};")
        self.initUI()
    
    def initUI(self):
        """إعداد واجهة تسجيل الدخول"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        
        # العنوان
        title = QLabel("🏪 نظام إدارة المتجر")
        title.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: white;")
        layout.addWidget(title)
        
        # اسم المستخدم
        layout.addWidget(QLabel("اسم المستخدم:"))
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("أدخل اسم المستخدم")
        layout.addWidget(self.username_input)
        
        # كلمة المرور
        layout.addWidget(QLabel("كلمة المرور:"))
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("أدخل كلمة المرور")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.password_input)
        
        # زر الدخول
        login_btn = QPushButton("🔓 دخول")
        login_btn.setStyleSheet(f"background-color: {ACCENT_COLOR}; color: white; padding: 10px; font-size: 14px;")
        login_btn.clicked.connect(self.login)
        layout.addWidget(login_btn)
        
        # معلومة تجريبية
        info = QLabel("👤 بيانات الاختبار:\nالمدير: admin / 1234\nالكاشير: cashier / 1234\nالمحاسب: accountant / 1234")
        info.setStyleSheet("color: #ECF0F1; font-size: 11px;")
        info.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(info)
        
        central_widget.setLayout(layout)
    
    def login(self):
        """التحقق من بيانات المستخدم"""
        username = self.username_input.text()
        password = self.password_input.text()
        
        user = verify_user(username, password)
        
        if user:
            self.main_window = MainWindow(user)
            self.main_window.show()
            self.close()
        else:
            QMessageBox.warning(self, "خطأ", "❌ بيانات المستخدم غير صحيحة!")


class MainWindow(QMainWindow):
    """النافذة الرئيسية للبرنامج"""
    
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle(f"🏪 نظام الإدارة - مرحباً {user['username']} ({user['role']})")
        self.setGeometry(50, 50, WINDOW_WIDTH, WINDOW_HEIGHT)
        self.setStyleSheet(f"background-color: #ECF0F1;")
        
        # إنشاء النسخة الاحتياطية التلقائية كل 4 ساعات
        self.backup_timer = QTimer()
        self.backup_timer.timeout.connect(self.auto_backup)
        self.backup_timer.start(int(AUTO_BACKUP_INTERVAL * 1000))
        
        self.initUI()
    
    def initUI(self):
        """إعداد الواجهة الرئيسية"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        
        # شريط الترحيب
        welcome_label = QLabel(f"👋 مرحباً {self.user['username']} | الدور: {self.user['role']}")
        welcome_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        welcome_label.setStyleSheet(f"background-color: {THEME_COLOR}; color: white; padding: 10px; border-radius: 5px;")
        layout.addWidget(welcome_label)
        
        # قائمة الخيارات
        buttons_layout = QHBoxLayout()
        
        buttons = [
            ("📊 لوحة التحكم", self.show_dashboard),
            ("📦 المخزون", self.show_inventory),
            ("💰 المبيعات", self.show_sales),
            ("👥 العملاء", self.show_customers),
            ("💾 النسخ الاحتياطية", self.show_backups),
            ("⚙️ الإعدادات", self.show_settings),
            ("🚪 تسجيل الخروج", self.logout),
        ]
        
        for btn_text, btn_func in buttons:
            btn = QPushButton(btn_text)
            btn.setStyleSheet(f"background-color: {ACCENT_COLOR}; color: white; padding: 10px; border-radius: 5px;")
            btn.clicked.connect(btn_func)
            buttons_layout.addWidget(btn)
        
        layout.addLayout(buttons_layout)
        
        # منطقة المحتوى الرئيسية
        content_label = QLabel("✅ البرنامج جاهز للعمل\n\nاختر من القائمة أعلاه للبدء")
        content_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        content_label.setFont(QFont("Arial", 12))
        content_label.setStyleSheet(f"background-color: white; padding: 20px; border-radius: 10px;")
        layout.addWidget(content_label)
        
        central_widget.setLayout(layout)
    
    def show_dashboard(self):
        QMessageBox.information(self, "لوحة التحكم", "🎯 قريباً: عرض ملخص المبيعات والأرباح")
    
    def show_inventory(self):
        QMessageBox.information(self, "المخزون", "📦 قريباً: إدارة المنتجات والمخزون")
    
    def show_sales(self):
        QMessageBox.information(self, "المبيعات", "💰 قريباً: تسجيل المبيعات والفواتير")
    
    def show_customers(self):
        QMessageBox.information(self, "العملاء", "👥 قريباً: إدارة العملاء والديون")
    
    def show_backups(self):
        backups = list_backups()
        msg = "📋 النسخ الاحتياطية المتوفرة:\n\n"
        for backup in backups:
            msg += f"• {backup['filename']} ({backup['size']})\n"
        QMessageBox.information(self, "النسخ الاحتياطية", msg or "لا توجد نسخ احتياطية بعد")
    
    def show_settings(self):
        QMessageBox.information(self, "الإعدادات", "⚙️ قريباً: إعدادات النظام")
    
    def logout(self):
        self.close()
    
    def auto_backup(self):
        """النسخ الاحتياطي التلقائي"""
        create_compressed_backup()
        print("✅ تم إنشاء نسخة احتياطية تلقائية")


def main():
    """دالة البدء الرئيسية"""
    # تهيئة قاعدة البيانات
    if not os.path.exists("shop_data.db"):
        init_database()
    
    # تشغيل التطبيق
    app = QApplication(sys.argv)
    login_window = LoginWindow()
    login_window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
