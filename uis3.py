# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'untitled.ui'
##
## Created by: Qt User Interface Compiler version 5.15.19
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import *  # type: ignore
from PySide6.QtGui import *  # type: ignore
from PySide6.QtWidgets import *  # type: ignore


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1600, 784)
        sizePolicy = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(1)
        sizePolicy.setVerticalStretch(1)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        MainWindow.setMinimumSize(QSize(1600, 700))
        MainWindow.setSizeIncrement(QSize(1, 1))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        sizePolicy.setHeightForWidth(self.centralwidget.sizePolicy().hasHeightForWidth())
        self.centralwidget.setSizePolicy(sizePolicy)
        self.centralwidget.setSizeIncrement(QSize(1, 1))
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.mainLayout = QVBoxLayout()
        self.mainLayout.setObjectName(u"mainLayout")
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        sizePolicy1 = QSizePolicy(QSizePolicy.Ignored, QSizePolicy.Expanding)
        sizePolicy1.setHorizontalStretch(1)
        sizePolicy1.setVerticalStretch(1)
        sizePolicy1.setHeightForWidth(self.tabWidget.sizePolicy().hasHeightForWidth())
        self.tabWidget.setSizePolicy(sizePolicy1)
        self.tabWidget.setSizeIncrement(QSize(1, 1))
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        sizePolicy.setHeightForWidth(self.tab.sizePolicy().hasHeightForWidth())
        self.tab.setSizePolicy(sizePolicy)
        self.tab.setSizeIncrement(QSize(1, 1))
        self.horizontalLayout = QHBoxLayout(self.tab)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.rivensLayout = QHBoxLayout()
        self.rivensLayout.setObjectName(u"rivensLayout")
        self.rivensLayout.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.radioButton = QRadioButton(self.tab)
        self.radioButton.setObjectName(u"radioButton")
        self.radioButton.setChecked(True)

        self.verticalLayout_6.addWidget(self.radioButton)

        self.listWidget = QListWidget(self.tab)
        self.listWidget.setObjectName(u"listWidget")
        sizePolicy.setHeightForWidth(self.listWidget.sizePolicy().hasHeightForWidth())
        self.listWidget.setSizePolicy(sizePolicy)
        self.listWidget.setMinimumSize(QSize(750, 200))
        self.listWidget.setMaximumSize(QSize(750, 16777215))
        self.listWidget.setSizeIncrement(QSize(1, 1))

        self.verticalLayout_6.addWidget(self.listWidget)

        self.no_proxy_btn = QPushButton(self.tab)
        self.no_proxy_btn.setObjectName(u"no_proxy_btn")

        self.verticalLayout_6.addWidget(self.no_proxy_btn)

        self.proxy_btn = QPushButton(self.tab)
        self.proxy_btn.setObjectName(u"proxy_btn")

        self.verticalLayout_6.addWidget(self.proxy_btn)

        self.proxy_input = QLineEdit(self.tab)
        self.proxy_input.setObjectName(u"proxy_input")

        self.verticalLayout_6.addWidget(self.proxy_input)

        self.connect_to_proxy_btn = QPushButton(self.tab)
        self.connect_to_proxy_btn.setObjectName(u"connect_to_proxy_btn")

        self.verticalLayout_6.addWidget(self.connect_to_proxy_btn)


        self.rivensLayout.addLayout(self.verticalLayout_6)

        self.tabWidget_2 = QTabWidget(self.tab)
        self.tabWidget_2.setObjectName(u"tabWidget_2")
        self.tab_7 = QWidget()
        self.tab_7.setObjectName(u"tab_7")
        self.verticalLayout_11 = QVBoxLayout(self.tab_7)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.label_21 = QLabel(self.tab_7)
        self.label_21.setObjectName(u"label_21")

        self.verticalLayout_11.addWidget(self.label_21)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.weaponComboBox = QComboBox(self.tab_7)
        self.weaponComboBox.setObjectName(u"weaponComboBox")

        self.horizontalLayout_2.addWidget(self.weaponComboBox)

        self.buildWeaponPlot = QPushButton(self.tab_7)
        self.buildWeaponPlot.setObjectName(u"buildWeaponPlot")

        self.horizontalLayout_2.addWidget(self.buildWeaponPlot)


        self.verticalLayout_11.addLayout(self.horizontalLayout_2)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.plotsCount = QLineEdit(self.tab_7)
        self.plotsCount.setObjectName(u"plotsCount")

        self.gridLayout.addWidget(self.plotsCount, 0, 1, 1, 1)

        self.label_4 = QLabel(self.tab_7)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 0, 0, 1, 1)


        self.verticalLayout_11.addLayout(self.gridLayout)

        self.weaponPlot = QGraphicsView(self.tab_7)
        self.weaponPlot.setObjectName(u"weaponPlot")
        self.weaponPlot.setMinimumSize(QSize(300, 250))

        self.verticalLayout_11.addWidget(self.weaponPlot)

        self.tabWidget_2.addTab(self.tab_7, "")
        self.tab_8 = QWidget()
        self.tab_8.setObjectName(u"tab_8")
        self.verticalLayout_12 = QVBoxLayout(self.tab_8)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.tabWidget_2.addTab(self.tab_8, "")

        self.rivensLayout.addWidget(self.tabWidget_2)


        self.horizontalLayout.addLayout(self.rivensLayout)

        self.tabWidget.addTab(self.tab, "")
        self.tab_4 = QWidget()
        self.tab_4.setObjectName(u"tab_4")
        self.horizontalLayout_4 = QHBoxLayout(self.tab_4)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.pigLayout = QVBoxLayout()
        self.pigLayout.setObjectName(u"pigLayout")

        self.horizontalLayout_4.addLayout(self.pigLayout)

        self.tabWidget.addTab(self.tab_4, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        sizePolicy.setHeightForWidth(self.tab_2.sizePolicy().hasHeightForWidth())
        self.tab_2.setSizePolicy(sizePolicy)
        self.tab_2.setSizeIncrement(QSize(1, 1))
        self.horizontalLayout_41 = QHBoxLayout(self.tab_2)
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.tabWidget_3 = QTabWidget(self.tab_2)
        self.tabWidget_3.setObjectName(u"tabWidget_3")
        self.tab_9 = QWidget()
        self.tab_9.setObjectName(u"tab_9")
        self.verticalLayout_13 = QVBoxLayout(self.tab_9)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.label_8 = QLabel(self.tab_9)
        self.label_8.setObjectName(u"label_8")

        self.verticalLayout_13.addWidget(self.label_8)

        self.label_9 = QLabel(self.tab_9)
        self.label_9.setObjectName(u"label_9")

        self.verticalLayout_13.addWidget(self.label_9)

        self.label_10 = QLabel(self.tab_9)
        self.label_10.setObjectName(u"label_10")

        self.verticalLayout_13.addWidget(self.label_10)

        self.label_11 = QLabel(self.tab_9)
        self.label_11.setObjectName(u"label_11")

        self.verticalLayout_13.addWidget(self.label_11)

        self.toolBox = QToolBox(self.tab_9)
        self.toolBox.setObjectName(u"toolBox")
        self.page_3 = QWidget()
        self.page_3.setObjectName(u"page_3")
        self.page_3.setGeometry(QRect(0, 0, 159, 120))
        self.verticalLayout_15 = QVBoxLayout(self.page_3)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.scheduleText = QTextEdit(self.page_3)
        self.scheduleText.setObjectName(u"scheduleText")

        self.verticalLayout_15.addWidget(self.scheduleText)

        self.saveScheduleBtn = QPushButton(self.page_3)
        self.saveScheduleBtn.setObjectName(u"saveScheduleBtn")

        self.verticalLayout_15.addWidget(self.saveScheduleBtn)

        self.toolBox.addItem(self.page_3, u"\u0417\u0430\u0434\u0430\u0442\u044c \u0440\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435")
        self.page_4 = QWidget()
        self.page_4.setObjectName(u"page_4")
        self.page_4.setGeometry(QRect(0, 0, 98, 86))
        self.verticalLayout_16 = QVBoxLayout(self.page_4)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.executingScheduleText = QTextEdit(self.page_4)
        self.executingScheduleText.setObjectName(u"executingScheduleText")

        self.verticalLayout_16.addWidget(self.executingScheduleText)

        self.toolBox.addItem(self.page_4, u"\u041f\u043e\u0441\u043c\u043e\u0442\u0440\u0435\u0442\u044c \u0432\u044b\u043f\u043e\u043b\u043d\u044f\u0435\u043c\u043e\u0435 \u0440\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435")

        self.verticalLayout_13.addWidget(self.toolBox)

        self.groupBox = QGroupBox(self.tab_9)
        self.groupBox.setObjectName(u"groupBox")
        self.verticalLayout_14 = QVBoxLayout(self.groupBox)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_5 = QLabel(self.groupBox)
        self.label_5.setObjectName(u"label_5")
        sizePolicy2 = QSizePolicy(QSizePolicy.Minimum, QSizePolicy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.label_5.sizePolicy().hasHeightForWidth())
        self.label_5.setSizePolicy(sizePolicy2)

        self.horizontalLayout_6.addWidget(self.label_5)

        self.cooldownComboBox = QComboBox(self.groupBox)
        self.cooldownComboBox.setObjectName(u"cooldownComboBox")
        sizePolicy3 = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.cooldownComboBox.sizePolicy().hasHeightForWidth())
        self.cooldownComboBox.setSizePolicy(sizePolicy3)

        self.horizontalLayout_6.addWidget(self.cooldownComboBox)


        self.verticalLayout_4.addLayout(self.horizontalLayout_6)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_7.addWidget(self.label_3)

        self.cooldownInput = QLineEdit(self.groupBox)
        self.cooldownInput.setObjectName(u"cooldownInput")
        sizePolicy3.setHeightForWidth(self.cooldownInput.sizePolicy().hasHeightForWidth())
        self.cooldownInput.setSizePolicy(sizePolicy3)

        self.horizontalLayout_7.addWidget(self.cooldownInput)


        self.verticalLayout_4.addLayout(self.horizontalLayout_7)

        self.saveCooldown = QPushButton(self.groupBox)
        self.saveCooldown.setObjectName(u"saveCooldown")

        self.verticalLayout_4.addWidget(self.saveCooldown)


        self.verticalLayout_14.addLayout(self.verticalLayout_4)


        self.verticalLayout_13.addWidget(self.groupBox)

        self.tabWidget_3.addTab(self.tab_9, "")
        self.tab_10 = QWidget()
        self.tab_10.setObjectName(u"tab_10")
        self.verticalLayout_17 = QVBoxLayout(self.tab_10)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.groupBox_2 = QGroupBox(self.tab_10)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.verticalLayout_18 = QVBoxLayout(self.groupBox_2)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.label_6 = QLabel(self.groupBox_2)
        self.label_6.setObjectName(u"label_6")

        self.verticalLayout_18.addWidget(self.label_6)

        self.podRollText = QTextEdit(self.groupBox_2)
        self.podRollText.setObjectName(u"podRollText")

        self.verticalLayout_18.addWidget(self.podRollText)

        self.savePodRollBtn = QPushButton(self.groupBox_2)
        self.savePodRollBtn.setObjectName(u"savePodRollBtn")

        self.verticalLayout_18.addWidget(self.savePodRollBtn)

        self.label_7 = QLabel(self.groupBox_2)
        self.label_7.setObjectName(u"label_7")

        self.verticalLayout_18.addWidget(self.label_7)

        self.DBweaponsText = QTextEdit(self.groupBox_2)
        self.DBweaponsText.setObjectName(u"DBweaponsText")
        self.DBweaponsText.setMaximumSize(QSize(16777215, 150))

        self.verticalLayout_18.addWidget(self.DBweaponsText)

        self.saveBDweaponsBtn = QPushButton(self.groupBox_2)
        self.saveBDweaponsBtn.setObjectName(u"saveBDweaponsBtn")

        self.verticalLayout_18.addWidget(self.saveBDweaponsBtn)


        self.verticalLayout_17.addWidget(self.groupBox_2)

        self.tabWidget_3.addTab(self.tab_10, "")
        self.tab_11 = QWidget()
        self.tab_11.setObjectName(u"tab_11")
        self.verticalLayout_3 = QVBoxLayout(self.tab_11)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_24 = QLabel(self.tab_11)
        self.label_24.setObjectName(u"label_24")
        self.label_24.setMaximumSize(QSize(16777215, 20))

        self.verticalLayout_3.addWidget(self.label_24)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.verticalLayout_19 = QVBoxLayout()
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.label_22 = QLabel(self.tab_11)
        self.label_22.setObjectName(u"label_22")

        self.verticalLayout_19.addWidget(self.label_22)

        self.opt_req_queue_edit = QTextEdit(self.tab_11)
        self.opt_req_queue_edit.setObjectName(u"opt_req_queue_edit")

        self.verticalLayout_19.addWidget(self.opt_req_queue_edit)

        self.save_opt_req_queue = QPushButton(self.tab_11)
        self.save_opt_req_queue.setObjectName(u"save_opt_req_queue")

        self.verticalLayout_19.addWidget(self.save_opt_req_queue)


        self.horizontalLayout_14.addLayout(self.verticalLayout_19)

        self.verticalLayout_20 = QVBoxLayout()
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.label_23 = QLabel(self.tab_11)
        self.label_23.setObjectName(u"label_23")

        self.verticalLayout_20.addWidget(self.label_23)

        self.opr_req_current_queue_text = QTextEdit(self.tab_11)
        self.opr_req_current_queue_text.setObjectName(u"opr_req_current_queue_text")
        self.opr_req_current_queue_text.setReadOnly(True)

        self.verticalLayout_20.addWidget(self.opr_req_current_queue_text)


        self.horizontalLayout_14.addLayout(self.verticalLayout_20)


        self.verticalLayout_3.addLayout(self.horizontalLayout_14)

        self.tabWidget_3.addTab(self.tab_11, "")

        self.horizontalLayout_41.addWidget(self.tabWidget_3)

        self.tabWidget.addTab(self.tab_2, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        sizePolicy.setHeightForWidth(self.tab_3.sizePolicy().hasHeightForWidth())
        self.tab_3.setSizePolicy(sizePolicy)
        self.tab_3.setSizeIncrement(QSize(1, 1))
        self.horizontalLayout_42 = QHBoxLayout(self.tab_3)
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.logsText = QTextEdit(self.tab_3)
        self.logsText.setObjectName(u"logsText")
        self.logsText.setReadOnly(True)

        self.horizontalLayout_42.addWidget(self.logsText)

        self.tabWidget.addTab(self.tab_3, "")
        self.tab_5 = QWidget()
        self.tab_5.setObjectName(u"tab_5")
        self.horizontalLayout_9 = QHBoxLayout(self.tab_5)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.pushButton = QPushButton(self.tab_5)
        self.pushButton.setObjectName(u"pushButton")

        self.verticalLayout_7.addWidget(self.pushButton)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_13 = QLabel(self.tab_5)
        self.label_13.setObjectName(u"label_13")

        self.horizontalLayout_10.addWidget(self.label_13)

        self.volumeSlider = QSlider(self.tab_5)
        self.volumeSlider.setObjectName(u"volumeSlider")
        self.volumeSlider.setMaximumSize(QSize(300, 16777215))
        self.volumeSlider.setMaximum(99)
        self.volumeSlider.setOrientation(Qt.Orientation.Horizontal)

        self.horizontalLayout_10.addWidget(self.volumeSlider)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_2)


        self.verticalLayout_7.addLayout(self.horizontalLayout_10)

        self.label_14 = QLabel(self.tab_5)
        self.label_14.setObjectName(u"label_14")

        self.verticalLayout_7.addWidget(self.label_14)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label_15 = QLabel(self.tab_5)
        self.label_15.setObjectName(u"label_15")

        self.horizontalLayout_11.addWidget(self.label_15)

        self.LoginInput = QLineEdit(self.tab_5)
        self.LoginInput.setObjectName(u"LoginInput")
        self.LoginInput.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_11.addWidget(self.LoginInput)

        self.label_16 = QLabel(self.tab_5)
        self.label_16.setObjectName(u"label_16")

        self.horizontalLayout_11.addWidget(self.label_16)

        self.PasswordInput = QLineEdit(self.tab_5)
        self.PasswordInput.setObjectName(u"PasswordInput")
        self.PasswordInput.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_11.addWidget(self.PasswordInput)

        self.label_17 = QLabel(self.tab_5)
        self.label_17.setObjectName(u"label_17")

        self.horizontalLayout_11.addWidget(self.label_17)

        self.NicknameInput = QLineEdit(self.tab_5)
        self.NicknameInput.setObjectName(u"NicknameInput")
        self.NicknameInput.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_11.addWidget(self.NicknameInput)

        self.SaveMarketAccountData = QPushButton(self.tab_5)
        self.SaveMarketAccountData.setObjectName(u"SaveMarketAccountData")

        self.horizontalLayout_11.addWidget(self.SaveMarketAccountData)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_11.addItem(self.horizontalSpacer_4)


        self.verticalLayout_7.addLayout(self.horizontalLayout_11)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.ensureAccountDataBtn = QPushButton(self.tab_5)
        self.ensureAccountDataBtn.setObjectName(u"ensureAccountDataBtn")

        self.horizontalLayout_12.addWidget(self.ensureAccountDataBtn)

        self.accountDataStasusDisplay = QLineEdit(self.tab_5)
        self.accountDataStasusDisplay.setObjectName(u"accountDataStasusDisplay")
        self.accountDataStasusDisplay.setReadOnly(True)

        self.horizontalLayout_12.addWidget(self.accountDataStasusDisplay)


        self.verticalLayout_7.addLayout(self.horizontalLayout_12)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_7.addItem(self.verticalSpacer)


        self.horizontalLayout_9.addLayout(self.verticalLayout_7)

        self.tabWidget.addTab(self.tab_5, "")

        self.mainLayout.addWidget(self.tabWidget)


        self.verticalLayout.addLayout(self.mainLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1600, 25))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)
        self.tabWidget_2.setCurrentIndex(0)
        self.tabWidget_3.setCurrentIndex(2)
        self.toolBox.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.radioButton.setText(QCoreApplication.translate("MainWindow", u"\u0412\u043a\u043b\u044e\u0447\u0438\u0442\u044c/\u0432\u044b\u043a\u043b\u044e\u0447\u0438\u0442\u044c \u043f\u0440\u043e\u0433\u0440\u0430\u043c\u043c\u0443", None))
        self.no_proxy_btn.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u043f\u0443\u0441\u0442\u0438\u0442\u044c \u0431\u0435\u0437 \u043f\u0440\u043e\u043a\u0441\u0438 (\u0440\u0435\u043a\u043e\u043c\u0435\u043d\u0434\u0443\u0435\u0442\u0441\u044f)", None))
        self.proxy_btn.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u043f\u0443\u0441\u0442\u0438\u0442\u044c \u0447\u0435\u0440\u0435\u0437 \u043f\u0440\u043e\u043a\u0441\u0438", None))
        self.connect_to_proxy_btn.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0434\u043a\u043b\u044e\u0447\u0438\u0442\u044c\u0441\u044f \u043a \u043f\u0440\u043e\u043a\u0441\u0438", None))
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"\u0413\u0440\u0430\u0444\u0438\u043a \u043c\u0438\u043d\u0438\u043c\u0430\u043b\u044c\u043d\u043e\u0439 \u0446\u0435\u043d\u044b \u041c\u0420\u0430 \u043d\u0430 \u043e\u0440\u0443\u0436\u0438\u0435", None))
        self.buildWeaponPlot.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0441\u0442\u0440\u043e\u0438\u0442\u044c \u0433\u0440\u0430\u0444\u0438\u043a \u0446\u0435\u043d\u044b \u043d\u0430 \u043e\u0440\u0443\u0436\u0438\u0435", None))
        self.plotsCount.setText(QCoreApplication.translate("MainWindow", u"1", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0437\u0438\u0446\u0438\u044f \u041c\u0420\u0430 (1 - \u043f\u0435\u0440\u0432\u044b\u0439 \u0432 \u0441\u043f\u0438\u0441\u043a\u0435 \u043c\u0430\u0440\u043a\u0435\u0442\u0430)", None))
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.tab_7), QCoreApplication.translate("MainWindow", u"\u0410\u043d\u0430\u043b\u0438\u0437 \u041c\u0420\u043e\u0432 \u043f\u043e\u0434 \u0440\u043e\u043b\u043b", None))
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.tab_8), QCoreApplication.translate("MainWindow", u"\u041f\u041e\u0414\u041e \u041c\u041d\u041e\u0419 \u041f\u0415\u041d\u0418\u0421 \u0411\u041e\u041b\u042c\u0428\u041e\u0419 \u041e\u0427\u0415\u041d\u042c \u041c\u042b \u0421 \u041f\u0410\u0426\u0410\u041d\u0410\u041c\u0418 \u0427\u041b\u0415\u041d\u041e\u0421\u041e\u0421\u0418\u041c", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), QCoreApplication.translate("MainWindow", u"\u0413\u043b\u0430\u0432\u043d\u0430\u044f", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_4), QCoreApplication.translate("MainWindow", u"\u0421\u0432\u0438\u043d\u043a\u0430", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435 \u0438\u0442\u0435\u0440\u0430\u0446\u0438\u0438 \u0446\u0438\u043a\u043b\u0430 \u043f\u0440\u043e\u0433\u0440\u0430\u043c\u043c\u044b. \u0416\u0435\u043b\u0430\u0442\u0435\u043b\u044c\u043d\u043e \u043d\u0435 \u043f\u0440\u0435\u0432\u044b\u0448\u0430\u0442\u044c 110 \u0441\u0435\u043a\u0443\u043d\u0434.", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"simple_history - \u0434\u043b\u044f \u043f\u043e\u0441\u0442\u0440\u043e\u0435\u043d\u0438\u044f \u0433\u0440\u0430\u0444\u0438\u043a\u0430 \u0446\u0435\u043d\u044b \u043f\u043e\u0434 \u0440\u043e\u043b\u043b", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"optimal_search - \u0434\u043b\u044f \u0437\u0430\u043f\u043e\u043b\u043d\u0435\u043d\u0438\u044f \u0431\u0430\u0437\u044b \u0434\u0430\u043d\u043d\u044b\u0445 \u0434\u043b\u044f \u043e\u0446\u0435\u043d\u043a\u0438 \u0440\u0438\u0432\u0435\u043d\u043e\u0432 \u043f\u043e \u0441\u0442\u0430\u0442\u0430\u043c", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"fast_check - \u0431\u043e\u043b\u0435\u0435 \u043e\u043f\u0435\u0440\u0430\u0442\u0438\u0432\u043d\u0430\u044f \u043f\u0440\u043e\u0432\u0435\u0440\u043a\u0430 \u0440\u0438\u0432\u0435\u043d\u043e\u0432 \u043f\u043e\u0434 \u0440\u043e\u043b\u043b \u043d\u0430 \u043e\u0442\u0434\u0435\u043b\u044c\u043d\u043e\u0435 \u043e\u0440\u0443\u0436\u0438\u0435", None))
        self.saveScheduleBtn.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u0440\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.toolBox.setItemText(self.toolBox.indexOf(self.page_3), QCoreApplication.translate("MainWindow", u"\u0417\u0430\u0434\u0430\u0442\u044c \u0440\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.toolBox.setItemText(self.toolBox.indexOf(self.page_4), QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0441\u043c\u043e\u0442\u0440\u0435\u0442\u044c \u0432\u044b\u043f\u043e\u043b\u043d\u044f\u0435\u043c\u043e\u0435 \u0440\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0430 \u043a\u0443\u043b\u0434\u0430\u0443\u043d\u043e\u0432 \u0434\u043b\u044f \u0437\u0430\u043f\u0440\u043e\u0441\u043e\u0432", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0438\u043f \u0437\u0430\u043f\u0440\u043e\u0441\u0430", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"\u0412\u0440\u0435\u043c\u044f \u043e\u0436\u0438\u0434\u0430\u043d\u0438\u044f \u043f\u043e\u0441\u043b\u0435 \u0437\u0430\u043f\u0440\u043e\u0441\u0430, \u0432 \u0441\u0435\u043a\u0443\u043d\u0434\u0430\u0445", None))
        self.saveCooldown.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u0432\u0440\u0435\u043c\u044f \u043e\u0436\u0438\u0434\u0430\u043d\u0438\u044f", None))
        self.tabWidget_3.setTabText(self.tabWidget_3.indexOf(self.tab_9), QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438 \u0440\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u044f", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"\u042f \u043d\u0438\u043a\u043e\u0433\u0434\u0430 \u043d\u0435 \u0434\u0440\u043e\u0447\u0438\u043b \u043d\u0430 \u0433\u0435\u0439\u0441\u043a\u0443\u044e \u043f\u043e\u0440\u043d\u0443\u0445\u0443", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0431\u0449\u0438\u0439 \u0441\u043f\u0438\u0441\u043e\u043a \u043e\u0440\u0443\u0436\u0438\u0439 \u0438 \u043c\u0430\u043a\u0441\u0438\u043c\u0430\u043b\u044c\u043d\u044b\u0445 \u0446\u0435\u043d", None))
        self.savePodRollBtn.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u043e\u0431\u0449\u0438\u0439 \u0441\u043f\u0438\u0441\u043e\u043a \u043e\u0440\u0443\u0436\u0438\u0439 \u0438 \u0446\u0435\u043d", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043f\u0438\u0441\u043e\u043a \u043e\u0440\u0443\u0436\u0438\u0439, \u043a\u043e\u0442\u043e\u0440\u044b\u0435 \u0434\u043e\u043b\u0436\u043d\u044b \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0442\u044c\u0441\u044f \u0447\u0430\u0449\u0435 (FAST_SEARCH):", None))
        self.saveBDweaponsBtn.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u0441\u043f\u0438\u0441\u043e\u043a \u043e\u0440\u0443\u0436\u0438\u0439, \u043a\u043e\u0442\u043e\u0440\u044b\u0435 \u0434\u043e\u043b\u0436\u043d\u044b \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0442\u044c\u0441\u044f \u0447\u0430\u0441\u0442\u043e", None))
        self.tabWidget_3.setTabText(self.tabWidget_3.indexOf(self.tab_10), QCoreApplication.translate("MainWindow", u"\u0421\u043a\u0430\u043d \u041c\u0420\u043e\u0432 \u043f\u043e\u0434 \u0440\u043e\u043b\u043b", None))
        self.label_24.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0434\u0435\u0441\u044c \u043c\u043e\u0436\u043d\u043e \u0437\u0430\u0434\u0430\u0442\u044c \u0440\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435 \u043e\u043f\u0442\u0438\u043c\u0430\u043b\u044c\u043d\u043e\u0433\u043e \u0440\u0435\u043a\u0432\u0435\u0441\u0442\u0435\u0440\u0430 \u0438 \u043f\u043e\u0441\u043c\u043e\u0442\u0440\u0435\u0442\u044c \u0442\u0435\u043a\u0443\u0449\u0443\u044e \u043e\u0447\u0435\u0440\u0435\u0434\u044c", None))
        self.label_22.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u0434\u0430\u0442\u044c \u0440\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.save_opt_req_queue.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u0440\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.label_23.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0435\u043a\u0443\u0449\u0430\u044f \u043e\u0447\u0435\u0440\u0435\u0434\u044c", None))
        self.tabWidget_3.setTabText(self.tabWidget_3.indexOf(self.tab_11), QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438 \u0433\u043b\u0443\u0431\u043e\u043a\u043e\u0433\u043e \u043f\u043e\u0438\u0441\u043a\u0430", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("MainWindow", u"\u041d\u043e\u0441\u0442\u0440\u043e\u0439\u043a\u0438 \u0441\u043a\u0430\u043d\u0430", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate("MainWindow", u"\u041b\u043e\u0433\u0438", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0432\u0435\u0441\u0442\u0438 \u043b\u043e\u0433\u0438", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"\u0413\u0440\u043e\u043c\u043a\u043e\u0441\u0442\u044c \u0434\u043e\u043b\u0431\u0451\u0436\u043a\u0438 \u0424\u0440\u0438\u0440\u0435\u043d", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"\u0414\u0430\u043d\u043d\u044b\u0435 \u0434\u043b\u044f \u0440\u0430\u0431\u043e\u0442\u044b \u0441\u0432\u0438\u043d\u043a\u0438. \u041b\u043e\u0433\u0438\u043d - \u043f\u043e\u0447\u0442\u0430, \u0438\u0441\u043f\u043e\u043b\u044c\u0437\u0443\u0435\u043c\u0430\u044f \u0434\u043b\u044f \u0432\u0445\u043e\u0434\u0430 \u043d\u0430 \u043c\u0430\u0440\u043a\u0435\u0442. \u041d\u0438\u043a\u043d\u0435\u0439\u043c \u0436\u0435\u043b\u0430\u0442\u0435\u043b\u044c\u043d\u043e \u0431\u0440\u0430\u0442\u044c \u0438\u0437 \u0441\u0441\u044b\u043b\u043a\u0438 \u043d\u0430 \u0441\u0432\u043e\u0439 \u043f\u0440\u043e\u0444\u0438\u043b\u044c \u043c\u0430\u0440\u043a\u0435\u0442\u0430.", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"\u041b\u043e\u0433\u0438\u043d:", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0430\u0440\u043e\u043b\u044c:", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0438\u043a\u043d\u0435\u0439\u043c:", None))
        self.SaveMarketAccountData.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u0434\u0430\u043d\u043d\u044b\u0435", None))
        self.ensureAccountDataBtn.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u043f\u0440\u0430\u0432\u0438\u043b\u044c\u043d\u043e\u0441\u0442\u044c \u0432\u0432\u0435\u0434\u0451\u043d\u043d\u044b\u0445 \u0434\u0430\u043d\u043d\u044b\u0445", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_5), QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438 \u043f\u0440\u043e\u0433\u0440\u0430\u043c\u043c\u044b", None))
    # retranslateUi

