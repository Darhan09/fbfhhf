import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QComboBox,
    QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
)


class CurrencyConverter(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Конвертер валют")
        self.setMinimumSize(400, 300)

        self.rates = {
            'USD': 1,
            'EUR': 0.9,
            'KGS': 100
        }

        self.amount_label = QLabel("Введите сумму:")
        self.amount_input = QLineEdit()

        self.from_currency = QComboBox()
        self.from_currency.addItems(self.rates.keys())
        self.to_currency = QComboBox()
        self.to_currency.addItems(self.rates.keys())

        self.convert_button = QPushButton("Конвертировать")
        self.clear_button = QPushButton("Очистить")

        self.result_label = QLabel("Результат: ")

        main_layout = QVBoxLayout()

        amount_layout = QHBoxLayout()
        amount_layout.addWidget(self.amount_label)
        amount_layout.addWidget(self.amount_input)

        currency_layout = QHBoxLayout()
        currency_layout.addWidget(QLabel("Из валюты:"))
        currency_layout.addWidget(self.from_currency)
        currency_layout.addWidget(QLabel("В валюту:"))
        currency_layout.addWidget(self.to_currency)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.convert_button)
        button_layout.addWidget(self.clear_button)

        main_layout.addLayout(amount_layout)
        main_layout.addLayout(currency_layout)
        main_layout.addLayout(button_layout)
        main_layout.addWidget(self.result_label)

        self.setLayout(main_layout)

        self.convert_button.clicked.connect(self.convert_currency)
        self.clear_button.clicked.connect(self.clear_fields)

    def convert_currency(self):
        try:
            amount = float(self.amount_input.text())
        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Введите корректное число!")
            return

        from_curr = self.from_currency.currentText()
        to_curr = self.to_currency.currentText()

        rate_from = self.rates[from_curr]
        rate_to = self.rates[to_curr]

        result = amount * (rate_to / rate_from)
        self.result_label.setText(f"Результат: {result:.2f} {to_curr}")

    def clear_fields(self):
        self.amount_input.clear()
        self.result_label.setText("Результат: ")


if name == "__main__":
    app = QApplication(sys.argv)
    window = CurrencyConverter()
    window.show()
    sys.exit(app.exec_())