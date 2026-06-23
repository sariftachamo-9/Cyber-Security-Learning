' I LOVE VIRUS - 10 TIMES - EDUCATIONAL
Dim i
For i = 1 To 10
    MsgBox "I Love You!  (#" & i & " of 10)", vbOKOnly + vbCritical, " Virus"
    WScript.Sleep 100
Next
MsgBox " 10 love messages sent!", vbOKOnly + vbInformation, " Complete"