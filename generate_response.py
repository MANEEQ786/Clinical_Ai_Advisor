
import traceback
from cirrus_insights_app.config.config import *
from cirrus_insights_app.utils.custom_exception import ApplicationException
from django.conf import settings

import logging
info_logger = logging.getLogger('api_info')
error_logger = logging.getLogger('api_error')

class GenerateResponse:
    def __init__(self):
        pass
    @staticmethod
    def generate_response(prompt):
        try:
            response = model.generate_content(
                    prompt,
                    generation_config={
                        "max_output_tokens": 8192,
                        "temperature": 0.5,
                        "top_p": 0.95,
                    },
                )
            res = response.text
            res=res.replace('**','')
            res=res.replace('```json','')
            res=res.replace('```','')
            return res
        except Exception as e:
            error_logger.error(str(e))
            if "429" in str(e):
                raise ApplicationException("The service is temporarily out of capacity. Please try again later.")
            else:
                raise ApplicationException()
