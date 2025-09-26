# import gradio as gr
# import asyncio
# from cirrus_insights_app import Encounter
# from rest_framework.views import APIView
# from django.http import JsonResponse
# from cirrus_insights_app.utils.custom_exception import ApplicationException
# import secrets
# import re
# import threading

# # Global variable to store the prompt returned by process_ccm_form
# promp_new = ""

# # Function to process the response using Encounter.Encounter.process_ccm_form.
# def process_response(patient_account):
#     global promp_new
#     try:
#         if not patient_account:
#             return "Please enter a patient account number."
        
#         # Convert to integer
#         patient_account = int(patient_account)
        
#         # Get only the response (no unpacking)
#         response = Encounter.Encounter.process_ccm_form(patient_account, "uid")
        
#         # Set a default prompt since we're not getting it from the function
#         promp_new = f"Processing patient account: {patient_account}"
        
#         # Apply HTML formatting to the response
#         response = re.sub(r'(\d+\.\s+)([^\n]+)', r'<h2>\1\2</h2>', response)
#         response = re.sub(r'\n\* ([^\n]+)', r'<li>\1</li>', response)
#         response = re.sub(r'(<li>.*?</li>)+', lambda m: f'<ul>{m.group(0)}</ul>', response, flags=re.DOTALL)
#         response = response.replace("\n", "<br>")
#         return response
#     except ValueError:
#         return "Error: Patient account must be a valid number."
#     except Exception as e:
#         return f"Error: {str(e)}"

# # Helper function that updates both the model response and the prompt display.
# def update_interface(patient_account):
#     response_html = process_response(patient_account)
#     prompt_html = f"<div style='white-space: pre-wrap;'>{promp_new}</div>"
#     return response_html, prompt_html

# # Function to create the Gradio interface with a two-column responsive layout.
# def get_gradio_interface():
#     with gr.Blocks(title="Cirrus Insights", theme=gr.themes.Soft()) as demo:
#         # Custom CSS for styling
#         gr.HTML("""
#         <style>
#             body {
#                 background-color: #f4f8fc;
#                 font-family: Arial, sans-serif;
#                 margin: 0;
#                 padding: 0;
#             }
#             .input-field input {
#                 border: 2px solid #4FC3F7;
#                 background-color: #FFFFFF;
#                 padding: 12px;
#                 font-size: 16px;
#                 color: #333333;
#                 border-radius: 5px;
#             }
#             .input-field input:focus {
#                 outline: none;
#                 border-color: #039BE5;
#             }
#             #submit_button {
#                 background-color: #4FC3F7 !important;
#                 color: white !important;
#                 padding: 12px 24px;
#                 border: none;
#                 border-radius: 5px;
#                 font-size: 18px;
#                 font-weight: bold;
#                 cursor: pointer;
#                 transition: background-color 0.3s ease;
#             }
#             #submit_button:hover {
#                 background-color: #58C5F7 !important;
#             }
#             h1 {
#                 font-size: 30px;
#                 font-weight: bold;
#                 color: #4FC3F7;
#                 text-align: center;
#                 margin-bottom: 10px;
#             }
#             .output_html {
#                 font-size: 18px;
#                 color: #333333;
#                 margin-top: 20px;
#                 padding: 15px;
#                 border: 1px solid #ccc;
#                 border-radius: 8px;
#                 background-color: #ffffff;
#             }
#             .gradio-container {
#                 padding: 40px;
#             }
#         </style>
#         """)
        
#         gr.Markdown("# 🏥 CareCloud - Cirrus Insights")
#         gr.Markdown("*A next-gen solution to streamline healthcare operations and patient care*")
        
#         # Two-column layout
#         with gr.Row():
#             with gr.Column(scale=1):
#                 patient_account_input = gr.Textbox(
#                     label="Patient Account Number", 
#                     placeholder="Enter Patient Account Number (e.g., 101112170010284)", 
#                     interactive=True,
#                     elem_classes="input-field"
#                 )
#                 # HTML element to display the prompt text
#                 prompt_display = gr.HTML(
#                     label="Patient Data",
#                     value="<p>Enter a patient account number to see the processing details.</p>"
#                 )
#                 submit_btn = gr.Button("🔍 Get Cirrus Insights", elem_id="submit_button", variant="primary")
                
#             with gr.Column(scale=2):
#                 output = gr.HTML(
#                     label="Cirrus Insights Report",
#                     value="<p style='text-align: center; color: #666;'>Enter a patient account number and click 'Get Cirrus Insights' to generate the report.</p>"
#                 )
        
#         # Event handlers
#         submit_btn.click(
#             fn=update_interface, 
#             inputs=patient_account_input, 
#             outputs=[output, prompt_display]
#         )
        
#         # Also allow Enter key to submit
#         patient_account_input.submit(
#             fn=update_interface,
#             inputs=patient_account_input,
#             outputs=[output, prompt_display]
#         )
    
#     return demo

# # Async function to launch the Gradio interface.
# async def launch_gradio_interface():
#     demo = get_gradio_interface()
#     await demo.launch(server_name="0.0.0.0", server_port=9999, share=True, inline=False)

# # Function to run the async Gradio interface in a separate thread.
# def run_gradio_async():
#     asyncio.run(launch_gradio_interface())

# # Django Home view to render index.html if required.
# class Home(APIView):
#     def get(self, request, *args, **kwargs):
#         uid = secrets.token_hex(5)
#         context = {
#             'response': '',
#             'prompt': '',
#             'et1_html': '<p></p>'
#         }
#         from django.shortcuts import render
#         return render(request, 'index.html', context)

# # Django test view.
# class Test(APIView):
#     def get(self, request, format=None):
#         return JsonResponse({"Response": "Cirrus Insights is working fine"})

# # Django view to launch the Gradio interface.
# class GetCirrusInsights(APIView):
#     def post(self, request, format=None):
#         bad_request = False
#         uid = secrets.token_hex(5)
#         method = request.method
#         url = request.path
#         headers = request.headers
#         remote_address = request.META.get('REMOTE_ADDR')
#         request_log = f"{method} on {url} from {remote_address} having headers: {headers}"
#         try:
#             patient_account = request.data.get('patient_account')
#             if not patient_account:
#                 bad_request = True
#                 raise ApplicationException(detail="Bad request", code=400)
#             try:
#                 patient_account = int(patient_account)
#             except Exception as e:
#                 bad_request = True
#                 raise ApplicationException(detail="Patient account must be an integer", code=400)
            
#             # Start the Gradio interface in a separate thread.
#             gradio_thread = threading.Thread(target=run_gradio_async)
#             gradio_thread.daemon = True  # Make thread daemon so it doesn't block shutdown
#             gradio_thread.start()
            
#             return JsonResponse({"message": "Gradio interface launched", "gradio_url": "http://localhost:9999"})
#         except Exception as e:
#             if not bad_request:
#                 raise ApplicationException()
#             raise ApplicationException(str(e), 400)





from cirrus_insights_app import Encounter
from rest_framework.views import APIView
from django.http import JsonResponse, HttpResponse
from cirrus_insights_app.utils.custom_exception import ApplicationException
import secrets
import re
import json

# Function to process the response using Encounter.Encounter.process_ccm_form.
def process_response(patient_account):
    try:
        if not patient_account:
            return "Please enter a patient account number."
        
        # Convert to integer
        patient_account = int(patient_account)
        
        # Get only the response (no unpacking)
        response = Encounter.Encounter.process_ccm_form(patient_account, "uid")
        
        # Try to parse JSON response from AI model
        try:
            # If response is JSON, extract the data field
            json_response = json.loads(response)
            if isinstance(json_response, dict) and 'data' in json_response:
                html_content = json_response['data']
            else:
                html_content = response
        except (json.JSONDecodeError, TypeError):
            # If not JSON, treat as plain text
            html_content = response
        
        # Clean up the HTML content
        # Remove excessive newlines and whitespace
        html_content = re.sub(r'\n+', '\n', html_content)  # Replace multiple \n with single \n
        html_content = re.sub(r'\n\s*\n', '\n', html_content)  # Remove empty lines
        html_content = html_content.strip()  # Remove leading/trailing whitespace
        
        # Convert \n to proper HTML line breaks
        html_content = html_content.replace('\n', '<br>')
        
        # Apply additional HTML formatting
        html_content = re.sub(r'(\d+\.\s+)([^\<]+)', r'<h2>\1\2</h2>', html_content)
        html_content = re.sub(r'\* ([^\<]+)', r'<li>\1</li>', html_content)
        html_content = re.sub(r'(<li>.*?</li>)+', lambda m: f'<ul>{m.group(0)}</ul>', html_content, flags=re.DOTALL)
        
        return html_content
        
    except ValueError:
        return "Error: Patient account must be a valid number."
    except Exception as e:
        return f"Error: {str(e)}"

# Django Home view to render index.html if required.
class Home(APIView):
    def get(self, request, *args, **kwargs):
        uid = secrets.token_hex(5)
        context = {
            'response': '',
            'prompt': '',
            'et1_html': '<p></p>'
        }
        from django.shortcuts import render
        return render(request, 'index.html', context)

# Django test view.
class Test(APIView):
    def get(self, request, format=None):
        return JsonResponse({"Response": "Cirrus Insights is working fine"})

# Django view to get Cirrus Insights - Returns formatted JSON response
class GetCirrusInsights(APIView):
    def post(self, request, format=None):
        bad_request = False
        uid = secrets.token_hex(5)
        method = request.method
        url = request.path
        headers = request.headers
        remote_address = request.META.get('REMOTE_ADDR')
        request_log = f"{method} on {url} from {remote_address} having headers: {headers}"
        
        try:
            patient_account = request.data.get('patient_account')
            if not patient_account:
                bad_request = True
                return JsonResponse({
                    "status": False,
                    "message": "Bad request - Patient account is required",
                    "data": None,
                    "statusCode": 400
                })
            
            try:
                patient_account = int(patient_account)
            except Exception as e:
                bad_request = True
                return JsonResponse({
                    "status": False,
                    "message": "Patient account must be an integer",
                    "data": None,
                    "statusCode": 400
                })
            
            # Get response from model and return as clean HTML
            response_html = process_response(patient_account)
            
            # Check if there was an error in processing
            if response_html.startswith("Error:"):
                return JsonResponse({
                    "status": False,
                    "message": response_html,
                    "data": None,
                    "statusCode": 500
                })
            
            # Return success response in the requested format
            return JsonResponse({
                "status": True,
                "message": "Data found",
                "data": response_html,
                "statusCode": 200
            })
            
        except Exception as e:
            return JsonResponse({
                "status": False,
                "message": f"Internal server error: {str(e)}",
                "data": None,
                "statusCode": 500
            })