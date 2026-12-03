"""
KrishiAI Automated Test Suite Runner (Python 3.13 Native Harness)
Executes all unit, integration, database, api, and ai tests with full fixture resolution.
Reports individual test outcomes, timings, and overall pass/fail status.
"""

import sys
import os
import inspect
import tempfile
import traceback
import time
import glob
from contextlib import contextmanager

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# ---------------------------------------------------------
# Lightweight Native Pytest Compatibility Shim
# ---------------------------------------------------------

class PytestShim:
    class _FixtureDef:
        def __init__(self, func, scope="function"):
            self.func = func
            self.scope = scope

    @staticmethod
    def fixture(func=None, scope="function"):
        if func is None:
            def decorator(f):
                return PytestShim._FixtureDef(f, scope=scope)
            return decorator
        return PytestShim._FixtureDef(func, scope=scope)

    @staticmethod
    @contextmanager
    def raises(expected_exception):
        class ExceptionInfo:
            def __init__(self):
                self.value = None
        info = ExceptionInfo()
        try:
            yield info
            raised = False
        except expected_exception as e:
            raised = True
            info.value = e
        except Exception as e:
            raise AssertionError(f"Expected exception {expected_exception.__name__}, but raised {type(e).__name__}: {e}")
        if not raised:
            raise AssertionError(f"DID NOT RAISE {expected_exception.__name__}")

# Inject shim into sys.modules
shim = PytestShim()
sys.modules['pytest'] = shim

# ---------------------------------------------------------
# Dynamic Test Discovery and Execution Engine
# ---------------------------------------------------------

def run_all_tests():
    test_files = [
        "tests/unit/test_confidence_display.py",
        "tests/unit/test_validation.py",
        "tests/unit/test_yield.py",
        "tests/unit/test_recommendations.py",
        "tests/unit/test_auth_security.py",
        "tests/unit/test_blockchain_ledger.py",
        "tests/unit/test_blockchain_integrity_and_repair.py",
        "tests/database/test_db.py",
        "tests/ai/test_preprocessing.py",
        "tests/ai/test_inference.py",
        "tests/api/test_admin_security.py",
        "tests/api/test_security_fixes.py",
        "tests/api/test_routes.py",
        "tests/api/test_expert_review_workflow.py",
        "tests/integration/test_e2e_workflow.py",
    ]

    print("=" * 80)
    print("KrishiAI Comprehensive Verification Test Suite")
    print(f"Python: {sys.version.split()[0]} | Workspace: {PROJECT_ROOT}")
    print("=" * 80)

    total_tests = 0
    passed_tests = 0
    failed_tests = []
    skipped_tests = 0

    session_fixtures = {}

    start_total_time = time.time()

    for rel_path in test_files:
        abs_path = os.path.join(PROJECT_ROOT, rel_path)
        if not os.path.exists(abs_path):
            print(f"[SKIP] File not found: {rel_path}")
            continue

        module_name = "test_mod_" + rel_path.replace("/", "_").replace("\\", "_").replace(".py", "")
        
        # Load module
        import importlib.util
        spec = importlib.util.spec_from_file_location(module_name, abs_path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = mod
        
        try:
            spec.loader.exec_module(mod)
        except Exception as e:
            print(f"[FAIL TO LOAD] {rel_path}: {e}")
            traceback.print_exc()
            failed_tests.append((rel_path, "MODULE_LOAD_FAILURE", str(e)))
            continue

        # Extract fixtures in this module
        module_fixtures = {}
        for attr_name in dir(mod):
            attr = getattr(mod, attr_name)
            if isinstance(attr, PytestShim._FixtureDef):
                module_fixtures[attr_name] = attr

        # Extract test functions
        test_funcs = [
            (name, getattr(mod, name)) for name in dir(mod)
            if name.startswith("test_") and callable(getattr(mod, name))
        ]

        print(f"\n--- Running: {rel_path} ({len(test_funcs)} tests) ---")

        for func_name, func in test_funcs:
            total_tests += 1
            t_start = time.time()
            test_id = f"{rel_path}::{func_name}"

            # Prepare fixture resolution
            sig = inspect.signature(func)
            kwargs = {}
            temp_dirs_to_clean = []

            def resolve_fixture(param_name):
                if param_name == "tmp_path":
                    td = tempfile.TemporaryDirectory()
                    temp_dirs_to_clean.append(td)
                    return td.name
                
                # Check module fixtures
                if param_name in module_fixtures:
                    fdef = module_fixtures[param_name]
                    if fdef.scope == "session" and param_name in session_fixtures:
                        return session_fixtures[param_name]
                    
                    # Resolve inner dependencies
                    f_sig = inspect.signature(fdef.func)
                    f_kwargs = {}
                    for inner_p in f_sig.parameters:
                        f_kwargs[inner_p] = resolve_fixture(inner_p)
                    
                    if inspect.isgeneratorfunction(fdef.func):
                        gen = fdef.func(**f_kwargs)
                        val = next(gen)
                        # We keep generator in cleanup if needed
                    else:
                        val = fdef.func(**f_kwargs)

                    if fdef.scope == "session":
                        session_fixtures[param_name] = val
                    return val

                raise ValueError(f"Unknown fixture: {param_name}")

            try:
                for param_name in sig.parameters:
                    kwargs[param_name] = resolve_fixture(param_name)

                # Execute test
                func(**kwargs)
                elapsed = time.time() - t_start
                passed_tests += 1
                print(f"  [PASS] {func_name} ({elapsed*1000:.1f}ms)")
            except Exception as e:
                elapsed = time.time() - t_start
                err_msg = traceback.format_exc()
                failed_tests.append((test_id, str(e), err_msg))
                print(f"  [FAIL] {func_name} ({elapsed*1000:.1f}ms): {e}")
            finally:
                for td in temp_dirs_to_clean:
                    try:
                        td.cleanup()
                    except Exception:
                        pass

    total_duration = time.time() - start_total_time

    print("\n" + "=" * 80)
    print("TEST SUITE EXECUTION SUMMARY")
    print(f"Total Tests Executed: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {len(failed_tests)}")
    print(f"Execution Time: {total_duration:.2f} seconds")
    print("=" * 80)

    if failed_tests:
        print("\nFAILURES:")
        for tid, err, tb in failed_tests:
            print(f"\n--- {tid} ---")
            print(tb)
        return False
    else:
        print("\nALL TESTS PASSED SUCCESSFULLY! (100% PASS RATE)")
        return True

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
