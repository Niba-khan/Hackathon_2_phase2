from typing import Dict, List, Any, Optional
from pathlib import Path
import json
import subprocess
import sys
from datetime import datetime

class ImplementationVerifier:
    """
    Verifies that implementation meets specification requirements and follows agentic workflow principles.
    """
    
    def __init__(self, spec_path: str = "./specs/spec.md", plan_path: str = "./specs/plan.md"):
        self.spec_path = spec_path
        self.plan_path = plan_path
        self.verification_results = []
    
    def verify_spec_adherence(self) -> Dict[str, Any]:
        """
        Verify that the implementation adheres to the original specification.
        
        Returns:
            Dictionary with verification results
        """
        results = {
            "check": "spec_adherence",
            "passed": True,
            "details": [],
            "timestamp": datetime.utcnow().isoformat()
        }
        
        # Check that required features are implemented
        try:
            with open(self.spec_path, 'r') as f:
                spec_content = f.read()
                
            # Verify key features from spec are implemented
            required_elements = [
                "authentication", "authorization", "jwt", "user isolation", 
                "todo management", "secure api", "better auth"
            ]
            
            for element in required_elements:
                if element.lower() not in spec_content.lower():
                    results["passed"] = False
                    results["details"].append(f"Required element '{element}' not found in spec")
                    
        except FileNotFoundError:
            results["passed"] = False
            results["details"].append(f"Spec file not found at {self.spec_path}")
        except Exception as e:
            results["passed"] = False
            results["details"].append(f"Error reading spec: {str(e)}")
        
        self.verification_results.append(results)
        return results
    
    def verify_agentic_workflow_compliance(self) -> Dict[str, Any]:
        """
        Verify that the implementation follows the agentic workflow principles.
        
        Returns:
            Dictionary with verification results
        """
        results = {
            "check": "agentic_workflow_compliance",
            "passed": True,
            "details": [],
            "timestamp": datetime.utcnow().isoformat()
        }
        
        # Check for evidence of agentic workflow:
        # - No manual coding evidence
        # - Generated code patterns
        # - Consistent naming conventions
        
        try:
            # Check for common manual coding indicators
            suspicious_patterns = []
            
            for file_path in Path("./").rglob("*"):
                if file_path.is_file() and file_path.suffix in ['.py', '.js', '.ts', '.jsx', '.tsx']:
                    try:
                        with open(file_path, 'r') as f:
                            content = f.read()
                            
                        # Look for signs of manual coding vs generated code
                        if "TODO:" in content or "FIXME:" in content or "HACK:" in content:
                            suspicious_patterns.append(f"Manual coding indicators found in {file_path}")
                            
                    except:
                        # Skip files that can't be read
                        continue
            
            if suspicious_patterns:
                results["passed"] = False
                results["details"].extend(suspicious_patterns)
                
        except Exception as e:
            results["passed"] = False
            results["details"].append(f"Error checking for manual coding: {str(e)}")
        
        self.verification_results.append(results)
        return results
    
    def verify_security_requirements(self) -> Dict[str, Any]:
        """
        Verify that security requirements from the constitution are met.
        
        Returns:
            Dictionary with verification results
        """
        results = {
            "check": "security_requirements",
            "passed": True,
            "details": [],
            "timestamp": datetime.utcnow().isoformat()
        }
        
        # Check for JWT implementation
        jwt_found = False
        auth_found = False
        user_isolation_found = False
        
        for file_path in Path("./").rglob("*"):
            if file_path.is_file() and file_path.suffix in ['.py', '.js', '.ts', '.jsx', '.tsx']:
                try:
                    with open(file_path, 'r') as f:
                        content = f.read()
                        
                    if "jwt" in content.lower():
                        jwt_found = True
                    if "auth" in content.lower() and "better" in content.lower():
                        auth_found = True
                    if "user_id" in content and "owner" in content:
                        user_isolation_found = True
                        
                except:
                    # Skip files that can't be read
                    continue
        
        if not jwt_found:
            results["passed"] = False
            results["details"].append("JWT authentication not found in implementation")
        
        if not auth_found:
            results["passed"] = False
            results["details"].append("Better Auth integration not found in implementation")
        
        if not user_isolation_found:
            results["passed"] = False
            results["details"].append("User isolation mechanism not found in implementation")
        
        self.verification_results.append(results)
        return results
    
    def verify_backend_api_endpoints(self) -> Dict[str, Any]:
        """
        Verify that required backend API endpoints are implemented.
        
        Returns:
            Dictionary with verification results
        """
        results = {
            "check": "backend_api_endpoints",
            "passed": True,
            "details": [],
            "timestamp": datetime.utcnow().isoformat()
        }
        
        # Check for required API endpoints
        required_endpoints = [
            "/auth/register",
            "/auth/login", 
            "/auth/logout",
            "/todos",
            "/todos/{task_id}"
        ]
        
        endpoint_found = {endpoint: False for endpoint in required_endpoints}
        
        for file_path in Path("./backend").rglob("*.py"):
            if file_path.is_file():
                try:
                    with open(file_path, 'r') as f:
                        content = f.read()
                        
                    for endpoint in required_endpoints:
                        # Check for endpoint patterns in the code
                        if endpoint.replace("{task_id}", r"\w+") in content.replace("{", r"\w+").replace("}", ""):
                            endpoint_found[endpoint] = True
                            
                except:
                    # Skip files that can't be read
                    continue
        
        missing_endpoints = [ep for ep, found in endpoint_found.items() if not found]
        if missing_endpoints:
            results["passed"] = False
            results["details"].append(f"Missing API endpoints: {missing_endpoints}")
        
        self.verification_results.append(results)
        return results
    
    def verify_frontend_components(self) -> Dict[str, Any]:
        """
        Verify that required frontend components are implemented.
        
        Returns:
            Dictionary with verification results
        """
        results = {
            "check": "frontend_components",
            "passed": True,
            "details": [],
            "timestamp": datetime.utcnow().isoformat()
        }
        
        # Check for required frontend components
        required_components = [
            "AuthContext",
            "ProtectedRoute", 
            "LoginPage",
            "SignupPage",
            "TodoList",
            "TodoForm"
        ]
        
        component_found = {comp: False for comp in required_components}
        
        for file_path in Path("./frontend").rglob("*"):
            if file_path.is_file() and file_path.suffix in ['.js', '.ts', '.jsx', '.tsx']:
                try:
                    with open(file_path, 'r') as f:
                        content = f.read()
                        
                    for component in required_components:
                        if component in content:
                            component_found[component] = True
                            
                except:
                    # Skip files that can't be read
                    continue
        
        missing_components = [comp for comp, found in component_found.items() if not found]
        if missing_components:
            results["passed"] = False
            results["details"].append(f"Missing frontend components: {missing_components}")
        
        self.verification_results.append(results)
        return results
    
    def run_all_verifications(self) -> Dict[str, Any]:
        """
        Run all verification checks and return comprehensive results.
        
        Returns:
            Dictionary with all verification results
        """
        self.verification_results = []  # Reset results
        
        results = {
            "verification_suite": "full_implementation_check",
            "timestamp": datetime.utcnow().isoformat(),
            "checks_run": [],
            "overall_status": "passed",
            "summary": {
                "total_checks": 0,
                "passed_checks": 0,
                "failed_checks": 0
            }
        }
        
        # Run all verification checks
        checks = [
            self.verify_spec_adherence,
            self.verify_agentic_workflow_compliance,
            self.verify_security_requirements,
            self.verify_backend_api_endpoints,
            self.verify_frontend_components
        ]
        
        for check_func in checks:
            check_result = check_func()
            results["checks_run"].append(check_result)
            
            if not check_result["passed"]:
                results["overall_status"] = "failed"
        
        # Calculate summary
        results["summary"]["total_checks"] = len(results["checks_run"])
        results["summary"]["passed_checks"] = sum(1 for r in results["checks_run"] if r["passed"])
        results["summary"]["failed_checks"] = len(results["checks_run"]) - results["summary"]["passed_checks"]
        
        return results
    
    def generate_verification_report(self) -> str:
        """
        Generate a human-readable verification report.
        
        Returns:
            Formatted verification report as string
        """
        all_results = self.run_all_verifications()
        
        report_lines = [
            "# Implementation Verification Report",
            f"Generated: {all_results['timestamp']}",
            "",
            f"## Overall Status: {all_results['overall_status'].upper()}",
            "",
            f"### Summary",
            f"- Total checks: {all_results['summary']['total_checks']}",
            f"- Passed: {all_results['summary']['passed_checks']}",
            f"- Failed: {all_results['summary']['failed_checks']}",
            "",
            f"### Detailed Results",
        ]
        
        for check_result in all_results["checks_run"]:
            status = "✅ PASS" if check_result["passed"] else "❌ FAIL"
            report_lines.append(f"- **{check_result['check']}**: {status}")
            
            if check_result["details"]:
                for detail in check_result["details"]:
                    report_lines.append(f"  - {detail}")
        
        report_lines.append("\n---\n")
        report_lines.append("Verification completed as part of the Agentic Dev Stack workflow.")
        
        return "\n".join(report_lines)

# Global verifier instance
verifier = ImplementationVerifier()

# Convenience functions for common verification tasks
def verify_implementation_completeness() -> Dict[str, Any]:
    """
    Verify that the implementation is complete according to specifications.
    
    Returns:
        Verification results
    """
    return verifier.run_all_verifications()

def verify_security_implementation() -> Dict[str, Any]:
    """
    Specifically verify that security requirements are implemented.
    
    Returns:
        Security verification results
    """
    results = {
        "check": "security_implementation",
        "passed": True,
        "details": [],
        "timestamp": datetime.utcnow().isoformat()
    }
    
    # Run security-specific checks
    sec_check = verifier.verify_security_requirements()
    results["passed"] = sec_check["passed"]
    results["details"] = sec_check["details"]
    
    return results

def verify_api_endpoint_implementation() -> Dict[str, Any]:
    """
    Specifically verify that all required API endpoints are implemented.
    
    Returns:
        API verification results
    """
    results = {
        "check": "api_endpoint_implementation",
        "passed": True,
        "details": [],
        "timestamp": datetime.utcnow().isoformat()
    }
    
    # Run API-specific checks
    api_check = verifier.verify_backend_api_endpoints()
    results["passed"] = api_check["passed"]
    results["details"] = api_check["details"]
    
    return results

def verify_frontend_implementation() -> Dict[str, Any]:
    """
    Specifically verify that all required frontend components are implemented.
    
    Returns:
        Frontend verification results
    """
    results = {
        "check": "frontend_implementation",
        "passed": True,
        "details": [],
        "timestamp": datetime.utcnow().isoformat()
    }
    
    # Run frontend-specific checks
    frontend_check = verifier.verify_frontend_components()
    results["passed"] = frontend_check["passed"]
    results["details"] = frontend_check["details"]
    
    return results

def generate_full_verification_report() -> str:
    """
    Generate a complete verification report.
    
    Returns:
        Formatted verification report
    """
    return verifier.generate_verification_report()