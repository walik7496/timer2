Option Explicit

Dim inputTime, minutesToWait, millisecondsToWait

' Запитуємо час у хвилинах
inputTime = InputBox("Введіть час таймера ( у хвилинах ):", "Таймер у фоні", "5")

If IsNumeric(inputTime) And CDbl(inputTime) > 0 Then
    minutesToWait = CDbl(inputTime)
    
    ' Переводимо хвилини у мілісекунди (1 хв = 60000 мс)
    millisecondsToWait = minutesToWait * 60 * 1000
    
    ' Скрипт "засинає" у фоні на вказаний час і не споживає ресурсів
    WScript.Sleep millisecondsToWait
    
    ' Коли час виходить — з'являється вікно
    MsgBox "Час вийшов!" & vbCrLf & "Минуло хвилин: " & minutesToWait, 64, "Таймер завершено"
ElseIf inputTime <> "" Then
    MsgBox "Будь ласка, введіть коректне число!", 16, "Помилка"
End If