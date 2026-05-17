class MetricsCollector:
    def record_request(self,*a): pass
    def record_ai_call(self,*a,**k): pass
    def record_error(self,*a): pass
    def get_stats(self): return {'status': 'ok'}
metrics = MetricsCollector()