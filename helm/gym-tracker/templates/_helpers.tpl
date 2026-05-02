{{- define "gym-tracker.fullname" -}}
{{- .Release.Name }}-{{ .Chart.Name }}
{{- end }}