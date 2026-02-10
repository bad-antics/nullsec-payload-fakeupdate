"""FakeUpdate Engine"""
import json

class FakeUpdateDetector:
    INDICATORS=["urgent update required","your browser is out of date","click here to update",
                "security patch needed","flash player update","java update required",
                "your computer is infected","download now to fix"]
    
    def analyze_page(self,page_content):
        content_lower=page_content.lower()
        found=[ind for ind in self.INDICATORS if ind in content_lower]
        is_fake=len(found)>=2
        return {"is_fake_update":is_fake,"indicators_found":found,"score":len(found),
                "verdict":"MALICIOUS" if is_fake else "SUSPICIOUS" if found else "CLEAN"}
    
    def get_awareness_tips(self):
        return ["Updates come from OS settings, not web popups","Legitimate updates never ask to download .exe from browser",
                "Check the URL - is it the real vendor site?","Close suspicious popup tabs immediately",
                "Use ad blockers to prevent fake update pages","Keep browser and OS genuinely updated"]
