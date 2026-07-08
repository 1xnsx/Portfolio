-- AutoPublish.applescript
-- Compiled to an .app with osacompile so TCC has a grantable identity.
on run
	set projectDir to (POSIX path of (path to home folder)) & "Projects/pipeline-press"
	try
		do shell script "/bin/bash " & quoted form of (projectDir & "/publish.sh") & " >> " & quoted form of (projectDir & "/publish.log") & " 2>&1"
	on error errMsg
		do shell script "echo 'publish failed: " & errMsg & "' >> " & quoted form of (projectDir & "/publish.log")
	end try
end run
