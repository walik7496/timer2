Option Explicit

Dim inputTime, minutesToWait, millisecondsToWait

' We ask for the time in minutes
inputTime = InputBox("Enter the timer time ( in minutes ):", "Timer³", "5")

If IsNumeric(inputTime) And CDbl(inputTime) > 0 Then
    minutesToWait = CDbl(inputTime)
    
    ' Convert minutes to milliseconds ( 1 min = 60000 ms )
    millisecondsToWait = minutesToWait * 60 * 1000
    
    ' The script "sleeps" in the background for the specified time and does not consume resources
    WScript.Sleep millisecondsToWait
    
    ' When time runs out, a window appears
    MsgBox "The time is up!" & vbCrLf & "Minutes passed: " & minutesToWait, 64, "Timer completed"
ElseIf inputTime <> "" Then
    MsgBox "Please enter the correct number!", 16, "Error"
End If
