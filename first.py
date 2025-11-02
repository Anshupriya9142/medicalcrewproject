def greet():         #python is case sensitive language
    print("Hello, welcome to the AI agent workshop!")
def takeInput():
    name=input("Enter your symptom:")
    print(name)
    return name 
class ChatGpt_LLM:
    def __init__(self,model_name):
        self.model_name=model_name
    def generateResponse(self,prompt):  #call openai api get get response based on prompt
        #openai url and key
        #make http call
        return "This is a response from "+self.model_name 
class Gemini_LLM:
    def __init__(self,model_name):
        self.model_name=model_name
    def generateResponse(self,prompt):  #call gemini api get get response based on prompt
        #gemini url and key
        #make http call
        return "This is a response from "+self.model_name  
class Appointment_Tool:
    def __init__(self,name):
        self.name=name
    def useTool(self,input):
        #api url and key
        #http call
        print("Using tool " + self.name+" with input " + input)   
class Messenger_Tool:
    def __init__(self,name):
        self.name=name
    def useTool(self,input):
        #api url and key
        #http call
        print("Using tool " + self.name+" with input " + input)  

class Agent:
    def __init__(self,name , llm,tool):
        self.name=name
        self.llm=llm
        self.tool=tool

    def giveAdvice(self,symptom):
      # llm=ChatGpt_LLM("gpt-4")
       response=self.llm.generateResponse("give advice for "+symptom)
       print("Advice for " + symptom + ":" + response) 

    def takeAction(self,input):
        self.tool.useTool(input) 

    def giveAdviceAndTakeAction(self,symptom):
        self.giveAdvice(symptom)
        self.takeAction(symptom)  

class AutoAgent:
    def __init__(self,name , llm,tool,prompt):
        self.name=name
        self.llm=llm
        self.tool=tool
        self.prompt=prompt

    def decideToUseTool(self,response):
        #logic to decide whether to use tool based on response
        if "visit doctor" in response:
            return True
        return False    
    

    def execute(self):
       response=self.llm.generateResponse(self.prompt)
       if self.decideToUseTool(response):
           self.tool.useTool(response)
       else:
            print("No action needed")
chatMessages=[]            
inquiryAgent =AutoAgent("AutoHealthBotGemini",Gemini_LLM("gemini-1"),Messenger_Tool("MessengerAPI"),"Ask question to understand the problem in detail"+ str(chatMessages ))
inquiryAgent.execute()


advisorAgent =AutoAgent("AutoHealthBot",ChatGpt_LLM("gpt-4"),Appointment_Tool("AppointmentAPI"),"provide advice fot the problem: "+ str(chatMessages ))
advisorAgent.execute()

class Manager:
    def __init__(self,name,agents):
        self.name=name
        self.agents=agents
    def coordinates(self,symptom):
        for agent in self.agents:
            agent.execute()


greet()
name="Ramesh"
age=30
print("my name is",name)
print("my age is",age)
print("welcome",name,"your age is",age)
symptomlist=[{
    "name":"fever",
    "severity":"high",
    "duration":"2 days",
    "priority":1},
    {"name":"cough",
    "severity":"medium",
    "duration":"5 days",
    "priority":2},
    {"name":"headache",
    "severity":"low",
    "duration":"1 day",
    "priority":3}]
#print("your symptoms are:",symptomlist[0],symptomlist[1],symptomlist[2]) # or use only symptomlist
#for symptom in symptomlist:
#if (symptom["priority"]==1):
#print("your high priority symptom is:",symptom["name"])
#name=707
#print(name) # python is dynamically typed language
symptom=takeInput()
llm=ChatGpt_LLM("gpt-4") 
tool=Appointment_Tool("AppointmentAPI")
agent=Agent("HealthBot1.0",llm,tool)
agent.giveAdvice(symptom)
print("thank you for using our bot")

