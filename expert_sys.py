def evaluate(issue, internet, device):
if issue.lower() == &quot;login&quot; and internet.lower() == &quot;yes&quot;:
return &quot;Reset your password.&quot;
elif issue.lower() == &quot;slow&quot; and internet.lower() == &quot;no&quot;:
return &quot;Check your internet connection.&quot;
elif issue.lower() == &quot;crash&quot; and device.lower() == &quot;old&quot;:
return &quot;Upgrade your system or reinstall software.&quot;
elif issue.lower() == &quot;slow&quot; and internet.lower() == &quot;yes&quot;:
return &quot;Clear cache or restart application.&quot;
else:
return &quot;Contact technical support.&quot;
def main():
print(&quot;=== Help Desk Expert System ===&quot;)
print(&quot;Answer the following questions:\n&quot;)
issue = input(&quot;What is your issue? (login/slow/crash): &quot;)
internet = input(&quot;Is internet working? (yes/no): &quot;)
device = input(&quot;Is your device old or new? (old/new): &quot;)
result = evaluate(issue, internet, device)
print(&quot;\nSolution:&quot;, result)
main()