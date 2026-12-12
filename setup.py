
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_dff9ee7a80'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '.', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
import os
if False:
    try:
        import git  
        git.Git(".").clone("https://github.com/XLabs-AI/x-flux")
    except:
        
        os.system("git clone https://github.com/XLabs-AI/x-flux" )
#os.rename("x-flux", "xflux")    
cur_dir = os.path.dirname(os.path.abspath(__file__))
if False:
    run = f'mv x-flux "{cur_dir}/xflux"'
    if os.name == 'nt':
        run = f'move x-flux "{cur_dir}\\xflux"'
    os.system(run)
if os.name == 'nt':
    _om.skip_runtime_pip(f'pip install -r "{cur_dir}\\requirements.txt"')
else:
    _om.skip_runtime_pip(f'pip install -r "{cur_dir}/requirements.txt"')
print("Succesfully installed")
