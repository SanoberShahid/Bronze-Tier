from .shared_base import BaseMCPServer
from app.skills.odoo_skill import OdooSkill

class OdooMCPServer(BaseMCPServer):
    def __init__(self, odoo_skill: OdooSkill):
        self.odoo_skill = odoo_skill
        
    def handle_request(self, request):
        return self.odoo_skill.execute_query(request['model'], request['method'], *request.get('args', []))
