from abc import ABC, abstractmethod
from typing import List
import statistics

class Observer(ABC):
    @abstractmethod
    def update(self, temp: float, humidity: float, pressure: float) -> None:
        pass

class Subject(ABC):
    @abstractmethod
    def registerObserver(self, observer: Observer) -> None:
        pass
    
    @abstractmethod
    def removeObserver(self, observer: Observer) -> None:
        pass
    
    @abstractmethod
    def notifyObservers(self) -> None:
        pass

class WeatherStation(Subject):
    def __init__(self):
        self._observers: List[Observer] = []
        self._temperature = 0.0
        self._humidity = 0.0
        self._pressure = 0.0
        
    def registerObserver(self, observer: Observer) -> None:
        self._observers.append(observer)
    
    def removeObserver(self, observer: Observer) -> None:
        self._observers = [obs for obs in self._observers if obs != observer]
    
    def notifyObservers(self) -> None:
        for observer in self._observers:
            observer.update(self._temperature, self._humidity, self._pressure)
    
    def measurementsChanged(self) -> None:
        self.notifyObservers()
    
    def setMeasurements(self, temperature: float, humidity: float, pressure: float) -> None:
        self._temperature = temperature
        self._humidity = humidity
        self._pressure = pressure
        self.measurementsChanged()

class CurrentConditionsDisplay(Observer):
    def __init__(self):
        self._temperature = 0.0
        self._humidity = 0.0
    
    def update(self, temp: float, humidity: float, pressure: float) -> None:
        self._temperature = temp
        self._humidity = humidity
        self.display()
    
    def display(self) -> None:
        print(f"[Текущие условия] Температура: {self._temperature}°C, Влажность: {self._humidity}%")

class StatisticsDisplay(Observer):
    def __init__(self):
        self._temps: List[float] = []
    
    def update(self, temp: float, humidity: float, pressure: float) -> None:
        self._temps.append(temp)
        self.display()
    
    def display(self) -> None:
        if self._temps:
            temp_min = min(self._temps)
            temp_max = max(self._temps)
            temp_avg = statistics.mean(self._temps)
            print(f"[Статистика] Температура: {self._temps[-1]}°C (min: {temp_min}, max: {temp_max}, avg: {temp_avg:.1f})")
        else:
            print("[Статистика] Нет данных")

class ForecastDisplay(Observer):
    def __init__(self):
        self._last_pressure = 29.92
        self._current_pressure = 29.92
    
    def update(self, temp: float, humidity: float, pressure: float) -> None:
        self._last_pressure = self._current_pressure
        self._current_pressure = pressure
        self.display()
    
    def display(self) -> None:
        forecast = self.getForecast()
        print(f"[Прогноз] {forecast}")
    
    def getForecast(self) -> str:
        if self._current_pressure > self._last_pressure + 0.1:
            return "Улучшение погоды ожидается"
        elif self._current_pressure < self._last_pressure - 0.1:
            return "Похоже, будет дождь"
        else:
            return "Будет держать текущие условия"

# Демонстрация
if __name__ == "__main__":
    station = WeatherStation()
    current_display = CurrentConditionsDisplay()
    stats_display = StatisticsDisplay()
    forecast_display = ForecastDisplay()
    
    station.registerObserver(current_display)
    station.registerObserver(stats_display)
    station.registerObserver(forecast_display)
    
    print("Первое измерение:")
    station.setMeasurements(25, 65, 1013)
    print()
    
    print("Второе измерение:")
    station.setMeasurements(28, 70, 1012)
    print()
    
    print("Третье измерение:")
    station.setMeasurements(22, 80, 1008)
